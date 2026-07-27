# Thermal-RGB Detection Fusion 

A Computer Vision pipeline that fuses object detections from collocated **RGB** and **Thermal** cameras using manual **Homography calibration**, perspective warping, and **Non-Maximum Suppression (NMS)**.

Instead of relying on heavy deep learning frameworks, this project uses classical OpenCV techniques—such as Otsu's thresholding and morphological operations—to detect objects across both spectrums, project thermal detections onto the RGB image plane, and merge overlapping bounding boxes into a unified set.

---

##  Key Features

* **Manual Homography Calibration:** Interactive point-and-click selection of corresponding reference points across RGB and Thermal views to compute the transformation matrix ($H$).
* **Classical Object Detection:** Fast, low-compute detection using Otsu's thresholding, morphological opening/closing, and contour retrieval.
* **Perspective Warping:** Accurate projection of thermal bounding box coordinates onto the RGB frame using `cv2.perspectiveTransform`.
* **Custom NMS Fusion:** Combines candidate bounding boxes from both modalities and applies an Intersection-over-Union (IoU) Non-Maximum Suppression algorithm to eliminate duplicate detections.

---
##  Prerequisites

* Python 3.8+
* OpenCV (`opencv-python`)
* NumPy

---

##  Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/Thermal-RGB-Detection-Fusion.git
   cd Thermal-RGB-Detection-Fusion

2. **Install required dependencies:**
   ```bash
   pip install opencv-python numpy
