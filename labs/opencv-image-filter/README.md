# OpenCV Image Filter

A computer vision project built with Python, OpenCV, and NumPy that transforms ordinary photos into artistic images - pencil sketch, cartoon, and watercolor effects - plus optional brightness, contrast, and color-tint adjustments. Everything runs in a single Jupyter notebook that is Google Colab ready.

## Project Description

This is a classical computer vision project (no machine learning required) that applies well-known image processing techniques to recreate popular photo-editing effects:

- **Pencil Sketch** - converts a photo into a black-and-white pencil drawing
- **Cartoon** - flattens colors into smooth regions and overlays bold edges for a cartoon look
- **Watercolor** - softens colors with repeated smoothing and adds painterly edges
- **Brightness & Contrast** - lets you adjust brightness, contrast, and add an RGB color tint

## What Your Application Does

Given an input image (`Pic.jpeg`), the notebook:

1. Loads and validates the image, resizing it for consistent output.
2. **Sketch effect:** converts to grayscale, inverts it, applies a Gaussian blur, inverts again, and blends the original grayscale with the blurred-inverted version (`addWeighted`) to create the classic "dodge" pencil-sketch look.
3. **Cartoon effect:** smooths the image with a bilateral filter (which preserves edges), extracts bold edges using median blur + adaptive thresholding, and combines them with a bitwise AND.
4. **Watercolor effect:** applies the bilateral filter repeatedly (7 passes), detects soft edges with Canny edge detection, and blends the smoothed image with the edge layer.
5. **Brightness/contrast/tint:** applies the `new_image = image * contrast + brightness` formula in NumPy and optionally adds a blue/green/red tint value.

Each effect is a reusable function (`sketch()`, `cartooning()`, `water_color()`) so effects can be applied to any image by changing the file path.

## Why You Used the Technologies You Used

- **OpenCV (cv2)** - the standard, battle-tested library for computer vision. It provides every operation used here (color space conversion, Gaussian/bilateral/median blur, adaptive thresholding, Canny edge detection, bitwise operations, and weighted blending) as fast, optimized C++ functions with a Python API.
- **NumPy** - images are just NumPy arrays, so brightness/contrast/tint adjustments become simple, vectorized math (`image * contrast + brightness`).
- **Jupyter Notebook / Google Colab** - lets you run each effect as a cell, see the result immediately next to the code, and tweak parameters interactively. It is the fastest way to experiment with image processing.

## Why Did You Build This Project?

I wanted to learn computer vision by building something visual and fun rather than working through abstract examples. Photo filters are a perfect playground: the results are immediate, easy to compare, and every step (blurring, thresholding, blending) teaches a core CV concept. It also gave me a hands-on understanding of how apps like Photoshop and Prisma achieve their effects.

## What Problem Does It Solve?

Creating sketch, cartoon, or watercolor versions of photos normally requires paid editing software and design skill. This project automates those artistic transformations in a few lines of code - anyone can drop in a photo and get stylized output instantly. More importantly, it solves a learning problem: it demystifies how digital image effects actually work by showing the exact pipeline (invert, blur, threshold, blend) behind each effect.

## What Did You Learn?

- How images are represented digitally (BGR channels, grayscale, HSV) and why OpenCV loads images as BGR instead of RGB.
- Why inverting + blurring + inverting creates a pencil-sketch "dodge" effect, and how `addWeighted` controls the blend.
- The difference between a Gaussian blur (smooths everything) and a bilateral filter (smooths while preserving edges) - the key to the cartoon look.
- How adaptive thresholding produces better edges than a fixed threshold for stylized outlines.
- How Canny edge detection works and how to tune `threshold1`/`threshold2`.
- Parameter tuning: small changes in kernel size, `sigmaColor`, `blockSize`, or `C` visibly change the output, so experimentation is part of the workflow.

## What Makes Your Project Stand Out?

- **Three artistic effects in one notebook** - sketch, cartoon, and watercolor - plus brightness/contrast/tint adjustment, so it covers the full range of classic photo filters.
- **Pure classical CV** - no machine learning models, GPU, or training data required; everything runs on CPU with well-understood OpenCV operations.
- **Zero-setup execution** - the notebook includes an "Open in Colab" badge, so anyone can run it in the browser without installing anything.
- **Clear, commented, reusable functions** - each effect is isolated in its own function, making it easy to extend with new filters.

## How to Install and Run the Project

### Option 1: Run in Google Colab (easiest)

1. Open the notebook in Colab using the badge at the top of the notebook (or go to [Google Colab](https://colab.research.google.com) and open the notebook from GitHub).
2. Upload an image named `Pic.jpeg` (or change the filename in the code cells) using the Colab file panel.
3. Run all cells (Runtime -> Run all).

### Option 2: Run locally with Jupyter

1. Install Python 3.7+.
2. Install the dependencies:

```bash
pip install opencv-python numpy jupyter
```

3. Start Jupyter:

```bash
jupyter notebook
```

4. Open `OpenCV_Image_Filters.ipynb` and make sure `Pic.jpeg` is in the same folder as the notebook.
5. Run the cells top to bottom.

> **Note for local runs:** the notebook displays images with `cv2_imshow` from `google.colab.patches`, which only exists in Colab. Locally, replace that import with Matplotlib (`from matplotlib import pyplot as plt` and `plt.imshow(...)` / `plt.show()`), or use `cv.imshow()` followed by `cv.waitKey(0)`.

### Usage

- Put any photo you like in the project folder and update the filename in the code (e.g., `cv.imread("your-photo.jpg")`).
- Call the function for the effect you want: `sketch()`, `cartooning()`, or `water_color()`.
- For brightness/contrast, run the last cell and enter values when prompted (e.g., brightness `1`, contrast `2`).
