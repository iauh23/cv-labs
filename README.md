# cv-labs

Five computer-vision labs, one capability each — every one built from scratch,
no framework doing the heavy lifting. Each lab is a self-contained folder with
its own code and README; the commit history mirrors the order they were built.

| Lab | Built | What it demonstrates |
| --- | --- | --- |
| [gif-maker](labs/gif-maker) | Jun 2025 | Video-segment → animated-GIF conversion (Python, imageio) |
| [rgb-thermal-blender](labs/rgb-thermal-blender) | Jul 2026 | Pixel-level fusion of RGB and thermal frames with alignment |
| [dual-modality-detector](labs/dual-modality-detector) | Jul 2026 | Thermal + RGB detection fusion with point-level evaluation |
| [opencv-image-filter](labs/opencv-image-filter) | Aug 2026 | Real-time image filters implemented from scratch with NumPy |
| [gesture-media-player](labs/gesture-media-player) | Aug 2026 | OpenCV hand tracking driving VLC playback control |

## Why this repo exists

Each of these started as a standalone repo. Consolidated into one, the
chronological commit history reads as a **learning curve** — the same five
skills, at five points in time, each a step up from the last.

## Running a lab

Every folder is standalone:

```bash
cd labs/<lab-name>
pip install -r requirements.txt   # where present
```

See each folder's README for specifics and sample inputs.