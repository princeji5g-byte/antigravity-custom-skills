---
name: wasm-reverse-engineering
description: "Expert WebAssembly (.wasm) reverse engineering, disassembly, linear memory analysis, section extraction, and binary bytecode manipulation."
---

# WebAssembly (.wasm) Reverse Engineering Skill

## 1. Core Architecture & Disassembly
- **Module Structure:** A WASM module is composed of 12 standard sections: Type, Import, Function, Table, Memory, Global, Export, Start, Element, Code, Data, and Custom.
- **Disassembly Commands:**
  - `wasm2wat input.wasm -o module.wat` -> Generates human-readable S-expressions.
  - `wasm-objdump -x -d input.wasm` -> Disassembles headers, function index maps, and instruction bytecode.
- **Linear Memory Management:**
  - WebAssembly operates on a continuous, unsegmented array of raw bytes (`WebAssembly.Memory`).
  - Heap growth via `memory.grow`.
  - Base pointers for string constants, structs, and dynamic buffers are resolved via offsets from the Data section or static data segments.

## 2. Dynamic Memory Inspection & Hooking
- **Accessing Heap from JS Runtime:**
  ```javascript
  // Read UTF8 string from WASM memory pointer
  function readWasmString(ptr, mem) {
      const bytes = new Uint8Array(mem.buffer, ptr);
      let len = 0;
      while (bytes[len] !== 0) len++;
      return new TextDecoder().decode(bytes.subarray(0, len));
  }
  ```
- **Function Import Hijacking:**
  - When instantiating `WebAssembly.instantiate(bytes, importObject)`, intercept external imports (e.g., `env`, `wasi_snapshot_preview1`) to log, redirect, or modify parameters passing between the host environment and WASM.

## 3. Bytecode Patching Rules
- Avoid shifting section byte offsets if editing raw binary opcodes.
- Use `nop` (`0x01`) padding when replacing instructions of larger byte length.
- When injecting new logic, prefer hooking exported runtime wrappers (`_emscripten_run_script` or exported C/C++ function pointers) to prevent binary offset corruption.

