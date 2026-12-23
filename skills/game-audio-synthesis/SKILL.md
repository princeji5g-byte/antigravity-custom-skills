---
name: game-audio-synthesis
description: "Zero-dependency procedural audio synthesis using Web Audio API for engines, drift tire squeals, turbo spool, and spatial soundscapes."
---

# Procedural Game Audio Synthesis Skill

## 1. Procedural Engine RPM Sound Synthesizer
- **Dual-Oscillator Model:**
  ```javascript
  class ProceduralEngineAudio {
      constructor(ctx) {
          this.ctx = ctx || new (window.AudioContext || window.webkitAudioContext)();
          this.osc1 = this.ctx.createOscillator();
          this.osc2 = this.ctx.createOscillator();
          this.gain = this.ctx.createGain();
          this.filter = this.ctx.createBiquadFilter();

          this.osc1.type = 'sawtooth';
          this.osc2.type = 'triangle';
          this.filter.type = 'lowpass';
          this.filter.frequency.value = 600;

          this.osc1.connect(this.filter);
          this.osc2.connect(this.filter);
          this.filter.connect(this.gain);
          this.gain.connect(this.ctx.destination);
      }

      setRPM(rpmRatio) { // 0.0 to 1.0
          const baseFreq = 45 + rpmRatio * 180;
          this.osc1.frequency.setTargetAtTime(baseFreq, this.ctx.currentTime, 0.05);
          this.osc2.frequency.setTargetAtTime(baseFreq * 0.5, this.ctx.currentTime, 0.05);
          this.filter.frequency.setTargetAtTime(400 + rpmRatio * 1600, this.ctx.currentTime, 0.05);
      }
  }
  ```

## 2. Tire Drift Squeal (White Noise + Bandpass Filter)
- Generate a 1-second white noise buffer.
- Route through a bandpass filter with high resonance (`Q = 8.0`) centered around 1800Hz.
- Modulate gain based on lateral tire slip angle ($|lpha_{	ext{slip}}| > 0.15	ext{ rad}$).

