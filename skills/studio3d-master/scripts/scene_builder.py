"""
Studio3D Master - Procedural Scene Builder Script
Generates production-ready 3D project JSON files for Studio3D Lite on user command.
"""

import json
import os
import math
import sys

PROJECTS_DIR = r"~\OneDrive\Desktop\browser-3d-studio\projects"

def ensure_projects_dir():
    os.makedirs(PROJECTS_DIR, exist_ok=True)

def create_floating_island_scene():
    """Generates a cyberpunk / floating low-poly island scene."""
    objects = []

    # 1. Base Floating Island
    objects.append({
        "name": "Island Base Cone",
        "primitiveType": "cone",
        "transform": {
            "position": [0, -1.2, 0],
            "rotation": [math.pi, 0, 0], # inverted cone pointing down
            "scale": [3.5, 2.5, 3.5]
        },
        "material": {
            "color": 0x21262d,
            "roughness": 0.8,
            "metalness": 0.2,
            "wireframe": False,
            "opacity": 1.0
        }
    })

    # 2. Island Surface Ground Plane
    objects.append({
        "name": "Grass Surface",
        "primitiveType": "cylinder",
        "transform": {
            "position": [0, 0.05, 0],
            "rotation": [0, 0, 0],
            "scale": [3.6, 0.2, 3.6]
        },
        "material": {
            "color": 0x2ed573,
            "roughness": 0.6,
            "metalness": 0.1,
            "wireframe": False,
            "opacity": 1.0
        }
    })

    # 3. Central Cyber Monolith / Crystal
    objects.append({
        "name": "Cyber Monolith",
        "primitiveType": "pyramid",
        "transform": {
            "position": [0, 1.5, 0],
            "rotation": [0, math.pi / 4, 0],
            "scale": [1.2, 3.0, 1.2]
        },
        "material": {
            "color": 0x00e5ff,
            "roughness": 0.1,
            "metalness": 0.9,
            "wireframe": False,
            "opacity": 0.9
        }
    })

    # 4. Orbiting Energy Ring (Torus)
    objects.append({
        "name": "Energy Ring",
        "primitiveType": "torus",
        "transform": {
            "position": [0, 1.6, 0],
            "rotation": [math.pi / 6, 0, math.pi / 8],
            "scale": [2.2, 2.2, 2.2]
        },
        "material": {
            "color": 0xffb300,
            "roughness": 0.2,
            "metalness": 0.8,
            "wireframe": True,
            "opacity": 0.8
        }
    })

    # 5. Floating satellite crystals
    for i in range(4):
        angle = (i / 4) * math.pi * 2
        r = 2.4
        objects.append({
            "name": f"Floating Shard {i+1}",
            "primitiveType": "box",
            "transform": {
                "position": [math.cos(angle) * r, 0.8 + (i % 2) * 0.4, math.sin(angle) * r],
                "rotation": [0.4 * i, 0.6 * i, 0.2 * i],
                "scale": [0.4, 0.8, 0.4]
            },
            "material": {
                "color": 0x7c4dff,
                "roughness": 0.2,
                "metalness": 0.7,
                "wireframe": False,
                "opacity": 1.0
            }
        })

    project_data = {
        "app": "Studio3D Lite",
        "version": "1.0.0",
        "timestamp": "2026-11-21T00:00:00.000Z",
        "sceneSettings": {
            "background": "#090d13",
            "ambientIntensity": 0.8,
            "sunIntensity": 1.6,
            "gridVisible": True,
            "axesVisible": True,
            "isLiteMode": True
        },
        "objects": objects
    }

    ensure_projects_dir()
    filepath = os.path.join(PROJECTS_DIR, "floating-cyber-island.json")
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(project_data, f, indent=2)
    print(f"[SUCCESS] Created demo scene at {filepath}")
    return filepath

if __name__ == "__main__":
    create_floating_island_scene()
