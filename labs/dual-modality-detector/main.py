import cv2 as cv
import numpy as np
from fusion import non_max_suppression, wrap_thermal_to_rgb

rgb_img = cv.imread(r'')
thermal_image = cv.imread(r'', cv.IMREAD_GRAYSCALE)
print(f"RGB image shape: {rgb_img.shape}")
print(f"Thermal image shape: {thermal_image.shape}")

rgb_image = cv.resize(rgb_img, (640, 512))

#Calibration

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



# Thermal image Processing 

ret, thermal_image_thresholding = cv.threshold(thermal_image, 0, 255, cv.THRESH_BINARY_INV + cv.THRESH_OTSU)
print("Otsu Threshold =", ret)

kernel = np.array([[1, 1, 1],
                  [1, 1, 1],
                  [1, 1, 1]], dtype=np.uint8)
                
morphed_thermal = cv.morphologyEx(thermal_image_thresholding, cv.MORPH_CLOSE, kernel, iterations=3)
morphed_thermal = cv.morphologyEx(morphed_thermal, cv.MORPH_OPEN, kernel, iterations=1 )

contours, _ = cv.findContours(morphed_thermal, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

rectangular_boxes_thermal = []
thermal_viz = cv.cvtColor(thermal_image, cv.COLOR_GRAY2BGR)

for cnt in contours:
  area = cv.contourArea(cnt)

  x, y, w, h = cv.boundingRect(cnt)
  print(f"Area={area:.1f}, x={x}, y={y}, w={w}, h={h}")

  if 50 < area < 4000:
    cv.drawContours(thermal_viz, [cnt], 0, (0, 255, 255), 2)
    rectangular_boxes_thermal.append((x, y, w, h))

print(f"Detected {len(rectangular_boxes_thermal)} objects in thermal image")    


 # RGB image Processing
image_conversion = cv.cvtColor(rgb_image, cv.COLOR_BGR2GRAY)
blurred_image = cv.GaussianBlur(image_conversion, (5,5), 3)

ret_rgb, rgb_thresh = cv.threshold(blurred_image, 0, 255, cv.THRESH_BINARY + cv.THRESH_OTSU)

morphed_rgb = cv.morphologyEx(rgb_thresh, cv.MORPH_CLOSE, kernel, iterations=1) 
morphed_rgb = cv.morphologyEx(morphed_rgb, cv.MORPH_OPEN, kernel, iterations=1)

contours, _ = cv.findContours(morphed_rgb, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)

rgb_boxes = []

for cnt in contours:
  area = cv.contourArea(cnt)

  x, y, w, h = cv.boundingRect(cnt)
  print(f"Area={area:.1f}, x={x}, y={y}, w={w}, h={h}")

  if 17 < area < 4000:
    cv.drawContours(rgb_image, [cnt], 0, (255, 255, 0), 2)
    rgb_boxes.append((x, y, w, h))

print(f"Detected {len(rgb_boxes)} objects in RGB image")

cv.imshow("RGB Detection", rgb_image)   
cv.imshow("Thermal Detection", thermal_viz)
cv.waitKey(0)
cv.destroyAllWindows()

thermal_boxes = wrap_thermal_to_rgb(M, rectangular_boxes_thermal)

master_list = thermal_boxes + rgb_boxes
print(f"Master list contains {len(master_list)} objects")

master_score = [ float( w *h) for (x,y,w,h) in master_list]

final_fused_boxes = non_max_suppression(master_list, master_score, iou_threshold=0.3)