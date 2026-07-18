import cv2 as cv
import numpy as np

rgb_image = cv.imread(r'rgb_image.jpg')
thermal_image = cv.imread(r'thermal_image.jpg', cv.IMREAD_GRAYSCALE)

rgb_height, rgb_width = rgb_image.shape[:2]
print(f"RGB image height: {rgb_height}")
print(f"RGB image width: {rgb_width}")


rgb_points, thermal_points = [], []
point_needed = 8

def mouse_callback_rgb(event, x, y, flags, param):
  if event == cv.EVENT_LBUTTONDOWN and len(rgb_points) < point_needed:
   rgb_points.append([x,y])

   cv.circle(rgb_image, (x,y), 2, (0,255, 0), -1)
   cv.putText(rgb_image, f"#{len(rgb_points)}", (x+10, y-10), cv.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), -1)
   cv.imshow("rgb",rgb_image)

def mouse_callback_thermal(event, x, y, flags, param):
  if event == cv.EVENT_LBUTTONDOWN and len(thermal_points) < point_needed:
   thermal_points.append([x,y])

   cv.circle(thermal_image, (x,y), 2, (255,255, 0), -1)
   cv.putText(thermal_image, f"#{len(thermal_points)}", (x+10, y-10), cv.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), -1)
   cv.imshow("thermal",thermal_image)

cv.imshow("rgb", rgb_image)
cv.imshow("thermal", thermal_image)

cv.setMouseCallback("rgb",mouse_callback_rgb )
cv.setMouseCallback("thermal",mouse_callback_thermal )


while len(rgb_points) < point_needed or len(thermal_points) < point_needed:
  if cv.waitKey(1) & 0xFF == ord('q'):
    break
cv.destroyAllWindows()

rgb_points_array = np.array(rgb_points, dtype= np.float32)
thermal_points_array = np.array(thermal_points, dtype= np.float32)

print(f"RGB points: {rgb_points_array.shape}")
print(f"Thermal points: {thermal_points_array.shape}")

np.savez('correspondence_points.npz', 
         rgb_points=rgb_points_array, 
         thermal_points=thermal_points_array)
print("Points saved!")

M, mask = cv.findHomography(thermal_points_array, rgb_points_array, cv.RANSAC, 3.0)   
print(f" Homograpghy Matrix: {M}")

thermal_aligned = cv.warpPerspective(thermal_image, M, (rgb_width, rgb_height))

false_color_thermal = cv.applyColorMap(thermal_aligned, cv.COLORMAP_JET)

blended_image = cv.addWeighted(rgb_image, 0.4, false_color_thermal, 0.6,0)
cv.imshow("Aligned Thermal Image", blended_image)
cv.waitKey(0)
cv.destroyAllWindows()
