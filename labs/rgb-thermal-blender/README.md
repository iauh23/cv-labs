## Requirements

- Python 3.8+
- [OpenCV](https://pypi.org/project/opencv-python/) (`cv2`)
- [NumPy](https://pypi.org/project/numpy/)

Install dependencies:

```bash
pip install opencv-python numpy
```

## Workflow

### 1. Calibrate (one-time, on a single pair)

```bash
python calibrate.py
```

Two windows open — one for the RGB image, one for the thermal image. Click
**matching** points in each window (8 by default). The script computes the
homography, saves the points to `correspondence_points.npz`, and previews a
blended result.


### 2. Batch-process a folder of pairs

```bash
python batch_process.py
```

Reads every `*.jpg` in `data/RGB/` and the matching `*.jpg` in
`data/thermal/`, resizes both to 640×512, warps the thermal image with the
saved homography, applies a JET colormap, and writes a blended
(40% RGB + 60% thermal) image to `data/output/`.

> **Note:** the script currently reads the homography from
> `correspondence_points.npz` and recomputes it via `cv.findHomography` with
> RANSAC. Make sure you've run `calibrate.py` first so that file exists.

## Configuration

The input / output paths are hard-coded at the top of each script:

| Script           | Variables to edit                                   |
| ---------------- | --------------------------------------------------- |
| `calibrate.py`   | `r'...\data\pair_1\rgb_image.jpg'`, `thermal_image.jpg` |
| `calibrate2.py`  | same as above                                       |
| `batch_process.py` | `rgb_dir`, `thermal_dir`, `output_dir`, `matrix_file` |

If you move the data folder, update those paths to match.
