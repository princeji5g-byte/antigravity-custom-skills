---
name: web-game-performance-profiling
description: "Techniques for achieving locked 60 FPS in WebGL web games: draw call reduction, garbage collection pause elimination, and texture compression."
---

# Web Game Performance & 60 FPS Profiling Skill

## 1. Frame Budget Standard (16.67ms)
- **Physics Tick:** <= 3.0ms (fixed 60Hz loop).
- **Game Logic & State:** <= 2.5ms.
- **WebGL Draw Calls:** <= 8.0ms.
- **Headroom Buffer:** >= 3.17ms.

## 2. Garbage Collection (GC) Defense
- **Zero Allocation in Game Loop:**
  - Never instantiate new objects (`new Vector3()`, `{ x: 0, y: 0 }`, or lambda closures) inside `Update()` or `render()`.
  - Pre-allocate scratch vectors and object pools during engine initialization.
  - Re-use temporary arrays: `arr.length = 0` instead of `arr = []`.

## 3. Draw Call Optimization
- Batch static scenery into single combined meshes (`BufferGeometryUtils.mergeGeometries`).
- Clamp device pixel ratio: `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2.0))`.
- Utilize frustum culling and distance LOD (Level of Detail) transitions for mountain tracks.

