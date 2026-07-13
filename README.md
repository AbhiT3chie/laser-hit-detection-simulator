# Laser Hit-Detection Simulator

A real-time hit-detection system that simulates core laser-tag game mechanics —
detecting a colored marker and registering a "hit" when it enters a target zone.

## Demo

![Demo](demo.png)

## Tech Stack

- Python
- OpenCV
- NumPy

## Setup

\`\`\`bash
pip install -r requirements.txt
python hit_detection.py
\`\`\`

## How it Works

- Uses HSV color-space masking to detect a red-colored marker in real time via webcam
- Tightened saturation/value thresholds to reliably distinguish the marker from skin tone and background
- Registers a "HIT" and increments score when the marker's center enters a defined target zone
- Designed to mirror the core mechanic of laser-tag gameplay: detecting when a moving object hits a target
