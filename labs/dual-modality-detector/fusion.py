import cv2 as cv
import numpy as np

def wrap_thermal_to_rgb(M, rectangular_boxes_thermal):
    thermal_boxes_rgb = []
    for (x,y,w,h) in rectangular_boxes_thermal:
        points = np.array([[[x,y], [x+w,y+h], [x+w, y], [x, y+h]]], dtype=np.float32)
        transformation_points = cv.perspectiveTransform(points, M)
        x_new, y_new, w_new, h_new = cv.boundingRect(transformation_points)
        thermal_boxes_rgb.append((x_new, y_new, w_new, h_new))

    return thermal_boxes_rgb


def compute_iou(boxA, boxB):
 
    xA = max(boxA[0], boxB[0])
    yA = max(boxA[1], boxB[1])
    xB = min(boxA[0] + boxA[2], boxB[0] + boxB[2])
    yB = min(boxA[1] + boxA[3], boxB[1] + boxB[3])
    
    # Compute intersection area
    interArea = max(0, xB - xA) * max(0, yB - yA)
    
    # Compute union area
    boxAArea = boxA[2] * boxA[3]
    boxBArea = boxB[2] * boxB[3]
    unionArea = boxAArea + boxBArea - interArea
    
    if unionArea == 0:
        return 0.0
    
    return interArea / float(unionArea)

def non_max_suppression(boxes, scores, iou_threshold=0.3):
    
    boxes = np.array(boxes, dtype=np.int32)
    scores = np.array(scores)
    
   
    order = scores.argsort()[::-1]
    
    keep = [] 
    
    while len(order) > 0:
        current_idx = order[0]
        keep.append(current_idx)
        
        remaining_indices = order[1:]
        indices_to_remove = []
        
        for i, rem_idx in enumerate(remaining_indices):
            iou = compute_iou(boxes[current_idx], boxes[rem_idx])
            if iou > iou_threshold:
                indices_to_remove.append(i)
        
        order = np.delete(remaining_indices, indices_to_remove)
    
    return [tuple(box) for box in boxes[keep]]