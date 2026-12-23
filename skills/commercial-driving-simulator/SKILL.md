---
name: commercial-driving-simulator
description: "Production-grade engineering specification for commercial 3D driving simulators (cars and motorcycles) combining Traffic Rider, Extreme Car Driving Simulator, and Indian Bikes Driving 3D."
---

# Commercial 3D Driving Simulator Skill

## 1. Dual-Mode Kinematic Invariants

### 4-Wheel Vehicles (Cars)
- **Fixed Timestep Loop:** Always run physics on a 60Hz fixed tick (`dt = 1/60`), sub-stepped at $4\times$ (`dt_sub = dt / 4`).
- **Raycast Suspension:** 4 independent vertical raycasts with Hooke's spring force ($F_s = -k \cdot x - c \cdot v$).
- **Speed-Sensitive Ackermann:** Inner wheel angle $\delta_i = \arctan\left(\frac{L}{R - W/2}\right)$, outer wheel angle $\delta_o = \arctan\left(\frac{L}{R + W/2}\right)$, attenuated by speed factor $1 / (1 + v/v_0)$.
- **Pacejka-Lite Lateral Slip:** Longitudinal traction coupled with lateral drift friction curves.

### 2-Wheel Vehicles (Motorcycles)
- **Gyroscopic Roll & Lean:**
  $$\phi_{\text{target}} = -\text{steer} \cdot \phi_{\max} \cdot \tanh\left(\frac{v}{12}\right) \quad (\phi_{\max} \approx 48^\circ)$$
- **Handlebar Counter-Steering Flick:**
  $$\Delta \delta_{\text{bars}} = -\text{steer} \cdot 4^\circ$$
- **Dynamic Wheelies:** Forward pitch moment under full throttle and high rear-wheel traction:
  $$\theta_{\text{wheelie}} \in [0^\circ, 65^\circ]$$
  Balance window $[35^\circ, 50^\circ]$ awards continuous combo points. Exceeding $65^\circ$ triggers a loop-out wipeout.
- **Stoppies & Endos:** Front brake weight transfer raising rear axle $[-35^\circ, 0^\circ]$.
- **Titanium Footpeg Sparks:** Particle spray triggered when $|\phi| \ge 42^\circ$ with tarmac collision bounce.

---

## 2. 5-Perspective Spring-Arm Rig
1. **Chase High:** Standard tactical perspective ($d = 6.5\text{m}, h = 2.4\text{m}$, spring lerp $0.12$).
2. **Cockpit / Helmet:** First-person view inside car cabin or on rider helmet with head-tilt roll and draft vibration.
3. **Hood / Tank:** Fixed perspective on front cowl/tank for extreme speed sensation.
4. **Cinematic Action:** Dynamic camera with sweep angles during jumps, drifts, and near-misses.
5. **Chase Low:** Aggressive low tarmac camera ($h = 0.9\text{m}$) emphasizing wheel offset, suspension travel, and sparks.
- **Dynamic Speed FOV:** $\text{FOV} = \text{FOV}_{\text{base}} + 18 \cdot \left(\frac{v}{v_{\max}}\right)^{1.4}$.

---

## 3. WebGL GPU Optimization & Audio Standards
- Strict GPU memory disposal: Always invoke `geometry.dispose()`, `material.dispose()`, and `texture.dispose()` on model unmount.
- Procedural WebAudio: Use native `AudioContext` with bandpass/waveshaper nodes for engine revs, tire squeal, and footpeg clatter without external MP3 asset dependency.
- ACESFilmicToneMapping & responsive DPR clamped to `Math.min(window.devicePixelRatio, 2.0)`.
