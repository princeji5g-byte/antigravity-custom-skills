# Extending Studio3D - Developer & Agent Guide

This specification guides Antigravity AI agents and developers on how to modify and extend Studio3D (`~\OneDrive\Desktop\browser-3d-studio`) to add advanced production features.

---

## 1. Adding a Keyframe Animation Timeline (`js/animationTimeline.js`)

### Objective
Allow the user to animate objects (translate, rotate, scale) across a 10-second timeline and export the animation as an animated `.glb` file.

### Implementation Steps
1. **Create `js/animationTimeline.js`**:
   - Maintains an array of tracks: `{ objectId, property, keyframes: [{ time, value }] }`.
   - Playhead scrubber: `currentTime` (0.0 to 10.0s).
   - Functions: `addKeyframe(object, time)`, `play()`, `pause()`, `seek(time)`.
2. **Three.js AnimationClip Export**:
   - Convert recorded keyframes into `THREE.VectorKeyframeTrack` and `THREE.QuaternionKeyframeTrack`.
   - Package into a `THREE.AnimationClip('Studio3DAnimation', duration, tracks)`.
   - Pass the clip to `GLTFExporter.parse(userObjectsGroup, onDone, onError, { animations: [clip], binary: true })`.
3. **UI Integration**:
   - Add a bottom dock in `index.html` with Play/Pause button, timeline track slider, and "+ Keyframe" button.
   - Bind timeline visibility toggle in the Top Toolbar.

---

## 2. Adding CSG Boolean Operations (Union, Subtract, Intersect)

### Objective
Enable Tinkercad/Blender style Boolean modeling directly in the browser.

### Implementation Steps
1. Add `three-bvh-csg` via import map or lightweight CSG library:
   ```json
   "three-bvh-csg": "https://cdn.jsdelivr.net/npm/three-bvh-csg@0.0.16/build/index.module.js"
   ```
2. Create `js/csgManager.js`:
   - `performBoolean(meshA, meshB, operation)`:
     - `operation`: `'union'` | `'subtract'` | `'intersect'`
     - Generates resulting `THREE.Mesh`, disposes original geometries/materials, and registers in SceneManager.
3. Add UI controls in Inspector when multiple objects or boolean targets are selected.

---

## 3. Adding Mesh Edit Mode (Vertex & Face Manipulation)

### Objective
Toggle between Object Mode and Edit Mode (via `Tab` key) to select and move individual vertices or faces.

### Implementation Steps
1. Create `js/editMode.js`:
   - On entering Edit Mode: generate a `Points` cloud helper representing vertex positions with selectable hover spheres.
   - Attach `TransformControls` to the selected vertex position buffer attribute.
   - On drag: update `geometry.attributes.position`, mark `needsUpdate = true`, and call `computeVertexNormals()`.
2. Undo/Redo integration:
   - Snapshot Float32Array vertex position buffer before and after drag.

---

## 4. Adding "Export for Website" Code Generator

### Objective
A 1-click button in the toolbar that generates a standalone, single-file HTML widget of the current 3D scene ready for embedding in any website.

### Implementation Steps
1. In `js/ioManager.js`, add `exportWebsiteSnippet(sceneManager)`:
   - Extracts all objects, geometries, material colors/roughness/metalness.
   - Builds an HTML template with inline Three.js code, responsive renderer, and mouse parallax.
2. In `js/uiController.js`, add a modal with a syntax-highlighted `<pre><code>` block and a "Copy to Clipboard" button.
