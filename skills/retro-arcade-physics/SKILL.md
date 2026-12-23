---
name: retro-arcade-physics
description: "Arcade driving physics simulation: Pacejka tire lateral friction curves, Ackermann geometry, weight transfer, drift slip dynamics, and jump trajectory math."
---

# Retro Arcade Driving Physics Skill

## 1. Pacejka-Lite Lateral Drift Model
- **Tire Slip Angle ($lpha$):**
  $$lpha = rctan\left(rac{v_y}{|v_x|}
ight) - \delta_{	ext{steer}}$$
- **Lateral Force ($F_y$):**
  $$F_y = D \cdot \sin\left(C \cdot rctan\left(B \cdot lpha - E \cdot (B \cdot lpha - rctan(B \cdot lpha))
ight)
ight)$$
- **Arcade Drift Transition:** When handbrake or counter-steer is applied, scale peak friction $D$ by $0.65$ and expand optimal slip angle $lpha_{	ext{peak}}$ to allow sustained high-angle slides.

## 2. Dynamic Weight Transfer
- Longitudinal acceleration transfers normal load $\Delta F_z$:
  $$\Delta F_z = rac{m \cdot a_x \cdot h_{	ext{CG}}}{L_{	ext{wheelbase}}}$$
- Front axle lightens during acceleration; front axle compresses during hard braking.

## 3. Jump Trajectory & Air Stabilization
- Air roll and pitch stabilization:
  $$	au_{	ext{air}} = -k_{	ext{air}} \cdot \omega_{	ext{angular}}$$
  Auto-align car up-vector with world ground normal upon landing to prevent jarring physics glitches.

