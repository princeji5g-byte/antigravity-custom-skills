---
name: studio3d-master
description: "Master control, automation, and extension engine for Studio3D on the user's laptop. Use when user asks to build 3D scenes, website 3D animations, hero models, modify or upgrade the Studio3D application, or run 3D commands."
---

# Studio3D Master Engine & Automation Skill

## 1. Overview & Operational Scope
This skill governs the local **Studio3D** modeling and animation studio located at:
`<WORKSPACE>/3d`

Studio3D is a lightweight, zero-build 3D modeling and animation lab built for both **autonomous AI execution** and **direct user creation**. It runs on any laptop (including 4 GB RAM / integrated GPUs) and supports direct double-click opening (`file:///`) as well as static deployment on platforms like InfinityFree / Integriti.

### Dual-Operating Modes
1. **AI Autonomous Mode (On User Command):**
   - The user gives high-level natural language prompts (e.g. *"Build a floating cyber island"*, *"Generate a website hero 3D animation with mouse parallax"*, *"Upgrade Studio3D with a keyframe timeline"*).
   - The agent writes JSON project files, creates procedural geometry, exports drop-in website animation bundles, or directly upgrades Studio3D's source code.
2. **User Direct Mode (Manual Creative Studio):**
   - The user double-clicks `index.html` from Windows Explorer to open the studio instantly.
   - The user models with Studio3D-style shortcuts (`G` Move, `R` Rotate, `S` Scale, `F` Focus, `Shift+D` Duplicate, `Del` Delete), uses Outliner and 2-way Inspector, and exports to `.GLB`, `.OBJ`, `.STL`, and `.JSON`.
3. **Continuous Evolutionary Architecture (Modifying & Adding Features):**
   - You are explicitly authorized to upgrade the app's codebase when the user requests new capabilities (shaders, booleans, timelines, edit mode, lighting presets) while preserving the lightweight, zero-build, < 100 KB file limits for Integriti / InfinityFree.

---

## 2. Core Architecture & File Layout
```
3d/
├── index.html           # Main studio UI, pinned Three.js CDN scripts, viewport canvas, modals
├── css/
│   └── style.css        # Dark studio theme (#0d1117), glassmorphism, responsive panels, widgets
├── js/
│   ├── sceneManager.js  # Scene, Camera, WebGLRenderer, studio lights, grid, Lite Mode, GPU disposal
│   ├── objectFactory.js # Primitives (Box, Sphere, Cylinder, Cone, Torus, Plane, Pyramid), floor physics
│   ├── transformTools.js# OrbitControls & TransformControls conflict-free handling, snapping, raycasting
│   ├── historyManager.js# 25-step capped undo/redo command stack (zero GPU buffer duplication)
│   ├── uiController.js  # Outliner sync, 2-way live inspector binding, HUD stats, toasts, modals
│   ├── ioManager.js     # Exporters (.GLB, .OBJ, .STL, .JSON) and loaders (.GLB, .OBJ, .JSON)
│   ├── main.js          # Coordinator, startup cube, guarded keyboard shortcuts
│   └── bundle.js        # Standalone bundle for zero-server / file:// double-click execution
└── projects/            # User-saved and agent-generated 3D project JSON files
```

---

## 3. How to Use Studio3D on User Command

When the user asks you to build, modify, or export 3D work, follow these workflows:

### A. Programmatic Scene Synthesis via Project JSON
To construct any 3D scene autonomously on user command:
1. Generate a project JSON file adhering to the Studio3D schema:
```json
{
  "app": "Studio3D Lite",
  "version": "1.0.0",
  "timestamp": "2026-11-21T18:00:00.000Z",
  "sceneSettings": {
    "background": "#0d1117",
    "ambientIntensity": 0.8,
    "sunIntensity": 1.4,
    "gridVisible": true,
    "axesVisible": true,
    "isLiteMode": true
  },
  "objects": [
    {
      "name": "Central Core",
      "primitiveType": "cylinder",
      "transform": {
        "position": [0, 1.0, 0],
        "rotation": [0, 0, 0],
        "scale": [1.5, 2.0, 1.5]
      },
      "material": {
        "color": "#00e5ff",
        "roughness": 0.25,
        "metalness": 0.85,
        "opacity": 1.0,
        "wireframe": false,
        "flatShading": false
      }
    }
  ]
}
```
2. Save it directly to:
   `<WORKSPACE>/3d/projects/<project-name>.json`
3. Inform the user they can load it via `File > Open Project (.json)` in the studio, or directly preview it.

---

## 4. Building 3D Website Animations (Hero, Scroll, Interactive)

One of Studio3D's premier roles is generating **production-ready 3D website animations** that can be dropped directly into any web page, hero section, or landing page.

### The 4 Production Website Animation Blueprints

#### Pattern 1: Hero Section Mouse Parallax & Floating Inertia
The classic high-converting SaaS/Product hero section where the 3D model gently floats and reacts to mouse movements with smooth lerp inertia.
```html
<!-- Drop-in 3D Hero Canvas -->
<div id="hero-3d-container" style="width: 100%; height: 500px; position: relative; overflow: hidden;"></div>

<script src="https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js"></script>
<script>
(function() {
  const container = document.getElementById('hero-3d-container');
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(45, container.clientWidth / container.clientHeight, 0.1, 100);
  camera.position.set(0, 0, 6);

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setSize(container.clientWidth, container.clientHeight);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.5));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  container.appendChild(renderer.domElement);

  // Studio Lighting
  scene.add(new THREE.AmbientLight(0xffffff, 0.8));
  const sun = new THREE.DirectionalLight(0x00e5ff, 1.5);
  sun.position.set(5, 8, 5);
  scene.add(sun);

  // 3D Model / Group
  const group = new THREE.Group();
  scene.add(group);

  // Add low-poly geometry (or load .glb via GLTFLoader)
  const geom = new THREE.TorusGeometry(1.2, 0.4, 24, 48);
  const mat = new THREE.MeshStandardMaterial({ color: 0x00e5ff, roughness: 0.2, metalness: 0.8 });
  const mesh = new THREE.Mesh(geom, mat);
  group.add(mesh);

  // Interactive Mouse Parallax (smooth lerp)
  let mouseX = 0, mouseY = 0;
  window.addEventListener('mousemove', (e) => {
    mouseX = (e.clientX / window.innerWidth - 0.5) * 1.5;
    mouseY = (e.clientY / window.innerHeight - 0.5) * 1.5;
  });

  // Animation Loop with Float & Sine Inertia
  let clock = new THREE.Clock();
  function animate() {
    requestAnimationFrame(animate);
    const time = clock.getElapsedTime();

    // Floating Sine Wave
    group.position.y = Math.sin(time * 1.2) * 0.18;
    mesh.rotation.y += 0.008;

    // Smooth Mouse Reaction
    group.rotation.y += (mouseX - group.rotation.y) * 0.05;
    group.rotation.x += (-mouseY - group.rotation.x) * 0.05;

    renderer.render(scene, camera);
  }
  animate();

  window.addEventListener('resize', () => {
    camera.aspect = container.clientWidth / container.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(container.clientWidth, container.clientHeight);
  });
})();
</script>
```

#### Pattern 2: GSAP ScrollTrigger 3D Storytelling / Camera Drive
As the user scrolls down the landing page, the camera orbits the model, rotates sections into view, or zooms into key product components.
- Pair Studio3D's exported `.glb` model with GSAP & ScrollTrigger:
```javascript
// Example GSAP ScrollTrigger Camera Rotation
gsap.registerPlugin(ScrollTrigger);

gsap.to(camera.position, {
  x: 5,
  y: 3,
  z: 5,
  scrollTrigger: {
    trigger: "#section-features",
    start: "top bottom",
    end: "bottom top",
    scrub: 1.5
  },
  onUpdate: () => camera.lookAt(0, 0, 0)
});
```

#### Pattern 3: Continuous Kinetic Showcase / Turntable
- Smooth 360-degree turntable showcase with drag-to-spin momentum.
- Ideal for e-commerce, 3D portfolios, and product cards.

#### Pattern 4: Cyberpunk / Neon GLSL Shaders & Holograms
- Custom GLSL vertex and fragment shaders for neon underglow, fresnel edge glow, audio-reactive pulses, and wireframe scanning waves.

---

## 5. Other 3D Animations & Capabilities

When asked to build other 3D animations:
1. **Keyframe Animations:**
   - Multi-channel tracks: `THREE.VectorKeyframeTrack` (Position), `THREE.QuaternionKeyframeTrack` (Rotation), `THREE.VectorKeyframeTrack` (Scale).
   - Assembled into `THREE.AnimationClip` and played via `THREE.AnimationMixer`.
   - Exported directly inside binary `.GLB` files so external engines (Studio3D, Unity, Unreal, Web) play them natively.
2. **Exploded View Animations:**
   - Animating sub-mesh offsets radially outward from the center bounding box so users can see internal engineering assemblies.
3. **Floating Ambient Particle Fields:**
   - Procedural `THREE.Points` with additive blending (`THREE.AdditiveBlending`) creating subtle cyber dust or tech sparkles around the models.

---

## 6. How to Modify & Extend Studio3D (Future-Proofing for Integriti)

You have full authority to modify and upgrade the Studio3D application codebase when new capabilities are requested by the user.

### Strict Extension Directives:
1. **Zero-Build & Native Compatibility:**
   - Never add npm/webpack/vite build steps that would break simple static file serving.
   - Use standard CDN links or self-contained vanilla ES scripts so the studio remains 100% compatible with **Integriti**, **InfinityFree**, and offline double-click.
2. **InfinityFree & Integriti File Rules:**
   - Keep every individual file `< 100 KB` to avoid hosting quota caps or security file scans.
   - Total bundle footprint must stay minimal.
3. **Modular Enhancement Blueprint:**
   - **Adding New Primitives:** Append geometry definition in `js/objectFactory.js`, add button in `index.html`, wire event in `js/uiController.js`.
   - **Adding Timeline / Keyframing:** Create `js/animationTimeline.js`, mount bottom dock above hint bar, integrate with `historyManager.js`.
   - **Adding Boolean CSG Operations:** Use lightweight `three-bvh-csg` to add Union, Difference, and Intersection operations.
   - **Adding Post-Processing:** Integrate `EffectComposer` with toggleable bloom or FXAA in `sceneManager.js`.

---

## 7. Cheatsheet: Commands You Understand

| User Command | Action by Agent |
|---|---|
| *"Build a [concept] scene"* | Generate clean JSON in `projects/`, spawn low-poly models, drop to floor, apply materials. |
| *"Export for website / Hero animation"* | Generate single self-contained drop-in HTML/CSS/JS snippet with mouse parallax and Three.js. |
| *"Add [feature] to Studio3D"* | Update source files (`index.html`, `js/`, `css/`), add UI controls, test with Edge, verify file sizes. |
| *"Make it work without server / double-click"* | Ensure global Three.js UMD scripts and bundled JS are used so `file:///` security isn't tripped. |
| *"Export 3D printable STL"* | Serialize user objects via `ioManager.exportSTL()`. |
