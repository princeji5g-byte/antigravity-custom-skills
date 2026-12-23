---
name: binary-asset-extraction
description: "Deep extraction and decoding of 3D meshes, textures, audio, and animations from proprietary web game binary formats (.binc, .data, .unityweb)."
---

# Binary Asset Extraction & Reconstruction Skill

## 1. Proprietary Blob Formats
- **`.binc` Files (Poki / Moonbird):**
  - Binary container file with gzip/deflate compression or custom offset headers.
  - Header inspection: Check first 4 bytes for magic signatures (`1F 8B` for gzip, `78 9C` for zlib).
- **`.unityweb` Data Archives:**
  - Unity WebGL serialized binary asset bundles containing vertex buffers, index buffers, and RGBA textures.

## 2. Vertex & Index Buffer Parsing
- Mesh vertices are typically stored as continuous arrays of `Float32` (Position: 3 floats, Normal: 3 floats, UV: 2 floats).
- Stride calculation: $	ext{Stride} = 8 	imes 4 = 32	ext{ bytes per vertex}$.
- Index buffers: Unsigned 16-bit (`Uint16Array`) or 32-bit (`Uint32Array`) integer triangles.

## 3. Audio & Texture Demuxing
- Search binary buffers for standard magic headers:
  - `RIFF....WAVE` -> Uncompressed WAV audio.
  - `OggS` -> Ogg Vorbis compressed audio stream.
  - `PNG


` -> PNG image file.
  - `ÿØÿ` -> JPEG image stream.

