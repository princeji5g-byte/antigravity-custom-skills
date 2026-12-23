# Antigravity Custom Skills Collection

A curated, sanitized, open-source collection of **19 custom AI Agent Skills** (`SKILL.md` + deep technical references + Python/FFmpeg scripts) for **Google Antigravity**, Claude Code, Cursor, Codex, and other `SKILL.md`-compatible coding agents.

> **Security & Privacy:** Every skill in this repo has been audited and stripped of API keys, OAuth tokens, credentials, personal/family files, local usernames/paths, and large third-party binary bundles.

## Skills Included (19 Custom Skills)

### Video Production & VFX (3)
- **[dangerous-vfx-editor](./skills/dangerous-vfx-editor/SKILL.md)** *(also standalone: [dangerous-vfx-editor](https://github.com/princeji5g-byte/dangerous-vfx-editor))* — **v2.0 Anti-Template** (`CREATIVE_DNA.json`): 8 audio worlds, 8 color worlds, 6 archetypes, 48 named VFX/transitions (organic non-diagonal + blade + 2.5D depth), 12 cropping styles, 117-video catalog & multi-AI workflow.
- **[hybrid-gpu-video-studio](./skills/hybrid-gpu-video-studio/SKILL.md)** — Hardware-tuned video production router (`h264_amf` / low-RAM guard), documentary motion graphics & voice-direction references (text/scripts only; no bundled third-party binaries).
- **[youtube-shorts-viral-revival](./skills/youtube-shorts-viral-revival/SKILL.md)** — High-retention Shorts metadata & `2.5s` scroll-stop hook standards.

### 3D, WebGL & UI Engineering (4)
- **[studio3d-master](./skills/studio3d-master/SKILL.md)** — 3D scene automation, website 3D animations & hero-model builder (`Three.js` + `scene_builder.py`).
- **[antigravity-design-expert](./skills/antigravity-design-expert/SKILL.md)** — Spatial, glassmorphism, GSAP & 3D CSS UI/UX engineering.
- **[webgl-shader-engineering](./skills/webgl-shader-engineering/SKILL.md)** — Custom GLSL vertex/fragment shaders, lighting, underglow, particles & ACES tone mapping.
- **[web-game-performance-profiling](./skills/web-game-performance-profiling/SKILL.md)** — Locked 60 FPS WebGL optimization: draw-call reduction, GC pause elimination, texture compression.

### Game Engineering, Physics & Procedural Audio (3)
- **[commercial-driving-simulator](./skills/commercial-driving-simulator/SKILL.md)** — 3D driving simulator spec for cars & motorcycles.
- **[retro-arcade-physics](./skills/retro-arcade-physics/SKILL.md)** — Pacejka tire lateral curves, Ackermann steering, weight transfer, drift & jump math.
- **[game-audio-synthesis](./skills/game-audio-synthesis/SKILL.md)** — Zero-dependency Web Audio API engine, tire squeal, turbo & spatial SFX synthesis.

### Reverse Engineering, WASM & Offline Bundling (5)
- **[wasm-reverse-engineering](./skills/wasm-reverse-engineering/SKILL.md)** — `.wasm` disassembly, linear memory analysis & bytecode inspection.
- **[binary-asset-extraction](./skills/binary-asset-extraction/SKILL.md)** — Decoding meshes, textures, audio & animations from web-game bundles.
- **[emscripten-runtime-hacking](./skills/emscripten-runtime-hacking/SKILL.md)** — Emscripten JS/WASM FFI hooking & runtime function table inspection.
- **[unity-webgl-modding](./skills/unity-webgl-modding/SKILL.md)** — Unity WebGL loader, `data.unityweb` & IL2CPP symbol analysis.
- **[anti-telemetry-offline-bundler](./skills/anti-telemetry-offline-bundler/SKILL.md)** — Self-contained offline web-game bundling patterns.

### Automation, Cloud & Multi-Agent Systems (4)
- **[cdp-headless-automation](./skills/cdp-headless-automation/SKILL.md)** — Chrome DevTools Protocol WebSocket automation & canvas benchmarking.
- **[firebase-spark-architect](./skills/firebase-spark-architect/SKILL.md)** — `$0/mo` Firebase Spark Free Tier debounced writes, local caching & Firestore security rules.
- **[multi-agent-fleet-commander](./skills/multi-agent-fleet-commander/SKILL.md)** — Autonomous multi-agent delegation & cross-agent auditing patterns.
- **[token-subagent-commander](./skills/token-subagent-commander/SKILL.md)** — Low-token orchestration & focused subagent routing.

## Install Any Skill

Copy any folder from `skills/<skill-name>/` into your agent's skills directory:
- **Google Antigravity (Windows):** `%USERPROFILE%\.gemini\config\skills\<skill-name>\`
- **Google Antigravity (macOS / Linux):** `~/.gemini/config/skills/<skill-name>/`

## Excluded Intentionally
- Personal/family files, local projects, raw media, client assets
- Any `.env`, API keys, OAuth tokens, credentials, or service-account configs
- Binary fonts/models (`.ttf`, `.onnx`, `.tflite`, `.mp4`, `.wav`, `.png`, `.jpg`)
- Third-party external skill packs

## License

[MIT](./LICENSE)
