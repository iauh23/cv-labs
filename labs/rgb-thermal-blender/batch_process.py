import numpy as np
import cv2 as cv
import glob
import os

rgb_dir = r""
thermal_dir = r""
output_dir = r""
matrix_file = r""

point_file = np.load(matrix_file)

rgb_pts = point_file['rgb_points']
thermal_pts = point_file['thermal_points']

M, mask = cv.findHomography(thermal_pts, rgb_pts, cv.RANSAC, 3.0)   
print(f" Homograpghy Matrix: {M}")


rgb_files = sorted(glob.glob(os.path.join(rgb_dir, '*.jpg')))
thermal_files = sorted(glob.glob(os.path.join(thermal_dir, '*.jpg')))

print(f"There are {len(rgb_files)} RGB images to process.")
print(f"There are {len(thermal_files)} thermal images to process.")


for rgb_file in rgb_files:
    rgb_filename = os.path.basename(rgb_file)
    thermal_file = os.path.join(thermal_dir, rgb_filename)
    output_file = os.path.join(output_dir, rgb_filename)

    rgb_image = cv.imread(rgb_file)
    thermal_image = cv.imread(thermal_file, cv.IMREAD_GRAYSCALE)

    h, w = 512, 640

    rgb_image_resized = cv.resize(rgb_image, (w,h))
    thermal_image_resized = cv.resize(thermal_image, (w,h))
 

    thermal_aligned = cv.warpPerspective(thermal_image_resized, M, (w, h))
    false_color_thermal = cv.applyColorMap(thermal_aligned, cv.COLORMAP_JET)
    blended_image = cv.addWeighted(rgb_image_resized, 0.4, false_color_thermal, 0.6,0)

    cv.imwrite(output_file, blended_image)
    print(f"Saved blended image to {output_file}")
