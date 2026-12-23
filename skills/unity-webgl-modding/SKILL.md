---
name: unity-webgl-modding
description: "Techniques for reverse engineering and modding Unity WebGL games, UnityLoader.js, framework.js, data.unityweb decompression, and IL2CPP symbol mapping."
---

# Unity WebGL Modding Skill

## 1. Unity WebGL Architecture
- **Runtime Stack:**
  1. `UnityLoader.js`: Handles browser compatibility, memory allocation, and asset downloading.
  2. `Build.json` / `Build.framework.js`: Emscripten compiled Unity engine framework.
  3. `Build.data.unityweb`: Compressed asset bundle containing meshes, textures, scenes, and audio.
  4. `Build.wasm.unityweb`: IL2CPP compiled C# game logic in WebAssembly.

## 2. UnityLoader Offline Decoupling
- **Removing External CDN & Poki Analytics:**
  - Locate `UnityLoader.instantiate` configuration in `index.html`.
  - Override `Module['companyName']` and redirect telemetry endpoints to `127.0.0.1` or empty no-op sinks.
  - Patch `UnityLoader.js` to bypass cross-origin Web Worker restrictions when running under `file://` or local `http://127.0.0.1`.

## 3. Unity C# to WebGL Messaging (`SendMessage`)
- **Direct Engine Injection:**
  ```javascript
  // Syntax: unityInstance.SendMessage(targetGameObject, methodName, parameter);
  unityInstance.SendMessage("GameManager", "UnlockAllCars", 1);
  unityInstance.SendMessage("PlayerVehicle", "SetSpeedMultiplier", 1.5);
  ```
- **Finding GameObjects:**
  - Search `framework.js` or `moonbird.wasm` for exported `SendMessage` strings to map target GameObject hierarchies.

