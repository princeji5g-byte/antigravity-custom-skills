---
name: emscripten-runtime-hacking
description: "Deep-level Emscripten SDK internals, JS/WASM FFI hooking, UTF8ToString/stringToUTF8 manipulation, stack allocation, and runtime function table interception."
---

# Emscripten Runtime Hacking Skill

## 1. Anatomy of an Emscripten Runtime (`moonbird.js` / `game.js`)
- **Module Life Cycle:**
  - `preRun` -> Executed before engine compilation.
  - `onRuntimeInitialized` -> Fired when WebAssembly instance is fully linked and memory is mapped.
  - `postRun` -> Main game loop startup.
- **The Core Script Bridge (`_emscripten_run_script`):**
  - High-performance C++ games embed string evaluation calls to execute JavaScript code:
    ```javascript
    function _emscripten_run_script(ptr) {
        var code = UTF8ToString(ptr);
        // Intercept, filter, or override incoming engine commands here
        eval(code);
    }
    ```

## 2. Advanced FFI Interception
- **Function Table Hooking (`wasmTable`):**
  - Function pointers in C++ are stored as integer indices in `Module['wasmTable']`.
  - Retrieve original: `const origFn = Module.wasmTable.get(fnIndex);`
  - Replace with hook: `Module.wasmTable.set(fnIndex, function(...args) { return origFn(...args); });`
- **Heap Value Extraction:**
  - `HEAP32[ptr >> 2]` -> Signed 32-bit integer (currency, player level, pointers).
  - `HEAPF32[ptr >> 2]` -> 32-bit floating point (speed, acceleration, coordinates).
  - `HEAP8[ptr]` -> Raw byte (character codes, boolean flags).

## 3. Safe Override Patterns
- Always isolate custom state in `window` or persistent `localStorage` wrappers.
- Never block Emscripten synchronous ticks with long-running async promises; use microtask debouncing or `requestAnimationFrame`.

