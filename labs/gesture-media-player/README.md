# Gesture-Controlled Media Player using OpenCV & VLC

A real-time media player you control with hand gestures instead of a keyboard or mouse. The app uses your webcam and computer vision to recognize hand gestures and maps them to VLC playback controls - play, pause, volume, and seek - creating a touchless, intuitive way to watch videos.

## Project Description

This is a computer vision + desktop automation project. It captures the webcam feed with OpenCV, detects and interprets hand gestures in real time using skin-color segmentation and contour analysis (no machine learning or external hand-tracking APIs), and controls a VLC media player through the `python-vlc` bindings.

Gesture mapping:

| Gesture | Action |
| --- | --- |
| Open palm | Play |
| Closed fist | Pause |
| One finger | Volume up (+10) |
| Two fingers | Volume down (-10) |
| Three fingers | Forward 10 seconds |

## What Your Application Does

1. **Captures the webcam feed** in a live loop with OpenCV (`VideoCapture(0)`).
2. **Detects the hand** by converting each frame to HSV color space, thresholding for skin tone, cleaning the mask with morphological opening/closing and Gaussian blur, then finding the largest contour.
3. **Filters out false positives** with a minimum contour area and a bounding-box aspect-ratio check, so random objects or small movements do not trigger actions.
4. **Classifies the gesture**:
   - Solidity (contour area / convex hull area) above 0.85 means a closed fist.
   - Otherwise, convexity defects are counted and filtered by depth and angle to estimate the number of extended fingers (1-3 fingers or open palm).
5. **Adds gesture stability** - a 5-frame buffer triggers an action only when the same gesture appears at least 3 times, and a 3-second cooldown prevents repeat triggers while holding a pose.
6. **Controls VLC** through `python-vlc`: play, pause, volume up/down, and seek forward 10 seconds. The VLC instance is configured with DirectDraw/waveout output modules to avoid common DirectX issues on Windows.
7. **Shows live feedback** - the detected gesture is drawn on the camera feed; press `q` to quit.

## Why You Used the Technologies You Used

- **OpenCV** - the standard library for real-time computer vision: frame capture, HSV conversion, morphological operations, blurring, contour detection, convex hull, and convexity defects are all built in and fast enough for real-time processing.
- **NumPy** - handles the array math behind HSV thresholds and the distance/angle calculations used to filter finger defects.
- **python-vlc** - the official Python bindings for VLC, giving direct programmatic control over playback (play, pause, volume, seek) without reinventing a media engine.
- **Python** - the right tool for rapid prototyping of CV + automation projects, with a huge ecosystem for both.

## Why Did You Build This Project?

I wanted to take computer vision beyond image processing and into a real, interactive application. A gesture-controlled media player is a tangible way to combine everything - real-time video, image processing, and hardware/software integration (webcam + VLC) - and it feels like a product, not just a demo. It also gave me hands-on experience with touchless interfaces, which are increasingly common in smart devices and accessibility tools.

## What Problem Does It Solve?

Physical remote controls and keyboards are not always convenient: your hands might be busy, dirty, or you might want a hands-free setup for presentations, kiosks, or accessibility reasons. This project replaces traditional input with hand gestures, so you can control video playback entirely through the camera. It also solves the engineering problem of making gesture recognition robust enough for real-time use - the hard part is not detecting a hand, but avoiding false triggers.

## What Did You Learn?

- **Skin detection in HSV** - HSV is far more robust than RGB for skin segmentation, and the lower/upper bounds matter a lot.
- **Morphological operations** - opening and closing clean up noise in the binary mask before contour detection.
- **Contour analysis** - finding the largest contour, computing area, bounding box, and aspect ratio to validate that the detected object is hand-like.
- **Convex hull & convexity defects** - the core technique for finger counting, plus angle-based filtering to count only real fingers.
- **Solidity as a fist detector** - a high solidity ratio reliably distinguishes a closed fist from an open hand.
- **Gesture stability & debouncing** - buffering detections and adding a cooldown dramatically reduces false positives; this is where most of the real-world reliability comes from.
- **Integrating external software** - driving VLC through its Python API and working around platform-specific issues (DirectX output modules).

## What Makes Your Project Stand Out?

- **A complete control set** - most gesture demos stop at one or two gestures; this controls play, pause, volume, and seeking.
- **Serious anti-false-positive engineering** - area threshold, aspect-ratio check, solidity, 5-frame gesture buffering, and a 3-second cooldown make the recognition stable enough for actual use.
- **Real application integration** - it controls a real media player (VLC) rather than just printing detected gestures to the console.
- **No machine learning required** - the whole pipeline is classical computer vision, so it runs on any machine with a webcam and is easy to understand and extend.

## How to Install and Run the Project

### Prerequisites

- Python 3.7+
- A webcam
- [VLC media player](https://www.videolan.org/vlc/) installed (required by `python-vlc`)

### Installation

1. Install the Python dependencies:

```bash
pip install opencv-python numpy python-vlc
```

2. Put a video file named `video.mp4` in the same folder as the script (or change the filename in the code: `media_new("video.mp4")`).

### Running

```bash
python "Gesture-Controlled Media Player using OpenCV & VLC.py"
```

- Show the required gesture in front of the camera to control playback (see the mapping table above).
- Press `q` while the camera window is focused to quit.

### Tips for Best Results

- Use bright, even lighting and a plain background - the skin-color detector works best that way.
- Keep your hand within the camera frame and roughly at the same distance.
- If detection is too sensitive or not sensitive enough, tune the skin HSV range (`lower_skin`/`upper_skin`), the minimum contour area (`10000`), or the defect depth threshold (`20000`) in `detect_hand_gesture()`.
