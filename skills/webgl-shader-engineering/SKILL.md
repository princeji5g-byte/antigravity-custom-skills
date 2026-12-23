---
name: webgl-shader-engineering
description: "Mastery of custom GLSL shaders, vertex/fragment pipelines, lighting models, neon underglow effects, particle systems, and ACES tone mapping."
---

# WebGL Shader Engineering Skill

## 1. Custom GLSL Neon Underglow Shader
- **Fragment Shader for Ground Projection:**
  ```glsl
  precision mediump float;
  varying vec2 vUv;
  uniform vec3 uColor;
  uniform float uPulse;

  void main() {
      // Distance from center of the car chassis
      float dist = length(vUv - vec2(0.5, 0.5)) * 2.0;
      float alpha = clamp(1.0 - dist, 0.0, 1.0);
      alpha = pow(alpha, 2.5) * (0.8 + 0.2 * sin(uPulse * 6.28));
      gl_FragColor = vec4(uColor * 1.5, alpha);
  }
  ```

## 2. ACES Filmic Tone Mapping Integration
- Always map HDR outputs to standard screen dynamic range:
  ```glsl
  vec3 ACESFilm(vec3 x) {
      float a = 2.51;
      float b = 0.03;
      float c = 2.43;
      float d = 0.59;
      float e = 0.14;
      return clamp((x * (a * x + b)) / (x * (c * x + d) + e), 0.0, 1.0);
  }
  ```

## 3. GPU Memory Disposal Directives
- **Zero-Leak Policy:**
  - Always clean up WebGL buffers: `gl.deleteBuffer(vbo)`, `gl.deleteTexture(tex)`, `gl.deleteProgram(prog)`.
  - In Three.js environments: Call `geometry.dispose()`, `material.dispose()`, and `texture.dispose()`.

