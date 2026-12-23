# Website 3D Animations Engineering Reference

This reference documents ready-to-use production patterns for translating 3D models created in Studio3D into high-performance web animations.

---

## 1. Interactive Hero Model (Mouse Parallax + Float Inertia)

Use this pattern when a user asks for a 3D model in a landing page hero section that gently floats and reacts to mouse movements:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>3D Hero Experience</title>
  <style>
    body { margin: 0; overflow: hidden; background: #090d13; }
    #hero-canvas { width: 100vw; height: 100vh; display: block; }
    .hero-overlay {
      position: absolute; top: 50%; left: 10%; transform: translateY(-50%);
      color: #fff; font-family: sans-serif; pointer-events: none; z-index: 10;
    }
  </style>
  <script type="importmap">
  {
    "imports": {
      "three": "https://cdn.jsdelivr.net/npm/three@0.168.0/build/three.module.js",
      "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.168.0/examples/jsm/"
    }
  }
  </script>
</head>
<body>
  <div class="hero-overlay">
    <h1 style="font-size: 3rem; margin: 0; background: linear-gradient(135deg, #00e5ff, #7c4dff); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Future in 3D</h1>
    <p style="color: #8b949e; font-size: 1.2rem;">Next-generation interactive web experiences.</p>
  </div>
  <canvas id="hero-canvas"></canvas>

  <script type="module">
    import * as THREE from 'three';
    import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

    const canvas = document.getElementById('hero-canvas');
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 100);
    camera.position.set(0, 0, 5);

    const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.5));
    renderer.toneMapping = THREE.ACESFilmicToneMapping;

    // Lighting
    const ambient = new THREE.AmbientLight(0xffffff, 0.8);
    scene.add(ambient);

    const sun = new THREE.DirectionalLight(0x00e5ff, 2.0);
    sun.position.set(5, 5, 5);
    scene.add(sun);

    const rim = new THREE.DirectionalLight(0xff007f, 1.5);
    rim.position.set(-5, -3, -2);
    scene.add(rim);

    // Target mesh / container
    const containerGroup = new THREE.Group();
    scene.add(containerGroup);

    // Placeholder geometry or load exported .glb
    const geom = new THREE.TorusKnotGeometry(1, 0.35, 100, 16);
    const mat = new THREE.MeshStandardMaterial({
      color: 0x161b22,
      roughness: 0.1,
      metalness: 0.9,
      wireframe: false
    });
    const mesh = new THREE.Mesh(geom, mat);
    containerGroup.add(mesh);

    // Mouse tracking with smooth lerp
    let mouseX = 0, mouseY = 0;
    let targetX = 0, targetY = 0;

    window.addEventListener('mousemove', (e) => {
      mouseX = (e.clientX / window.innerWidth - 0.5) * 2;
      mouseY = -(e.clientY / window.innerHeight - 0.5) * 2;
    });

    // Resize
    window.addEventListener('resize', () => {
      camera.aspect = window.innerWidth / window.innerHeight;
      camera.updateProjectionMatrix();
      renderer.setSize(window.innerWidth, window.innerHeight);
    });

    // Clock
    const clock = new THREE.Clock();

    function animate() {
      requestAnimationFrame(animate);
      const elapsed = clock.getElapsedTime();

      // Floating sine-wave
      containerGroup.position.y = Math.sin(elapsed * 1.5) * 0.15;
      
      // Auto gentle spin
      mesh.rotation.y = elapsed * 0.4;
      mesh.rotation.x = elapsed * 0.2;

      // Mouse Parallax Lerp
      targetX += (mouseX - targetX) * 0.05;
      targetY += (mouseY - targetY) * 0.05;
      containerGroup.rotation.y = targetX * 0.6;
      containerGroup.rotation.x = -targetY * 0.4;

      renderer.render(scene, camera);
    }
    animate();
  </script>
</body>
</html>
```

---

## 2. GSAP ScrollTrigger 3D Camera Drive

When a multi-section landing page requires the 3D model to change angles, rotate, or disassemble on scroll:

```javascript
import gsap from 'https://cdn.jsdelivr.net/npm/gsap@3.12.5/index.js';
import { ScrollTrigger } from 'https://cdn.jsdelivr.net/npm/gsap@3.12.5/ScrollTrigger.js';
gsap.registerPlugin(ScrollTrigger);

// Timeline driving camera position and model rotation on scroll
const tl = gsap.timeline({
  scrollTrigger: {
    trigger: '#scroll-container',
    start: 'top top',
    end: 'bottom bottom',
    scrub: 1.2
  }
});

// Section 1 -> Section 2: Orbit to Side View
tl.to(camera.position, { x: 4, y: 1, z: 2, ease: 'power2.inOut' }, 0);
tl.to(model.rotation, { y: Math.PI / 2, ease: 'power2.inOut' }, 0);

// Section 2 -> Section 3: Close-up zoom
tl.to(camera.position, { x: 0, y: 0.5, z: 1.5, ease: 'power2.inOut' }, 1);
```

---

## 3. Kinetic Turntable with Touch / Drag Spin

For interactive product showcases:
- Allow 360-degree drag spinning with angular momentum decay.
- Automatically resume gentle auto-rotation after 2 seconds of inactivity.
