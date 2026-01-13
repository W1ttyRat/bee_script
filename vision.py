import cv2
import numpy as np

def detect_green(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    lower = np.array([35, 80, 80])
    upper = np.array([85, 150, 150])

    mask = cv2.inRange(hsv, lower, upper)
    count = cv2.countNonZero(mask)

    return count > 12000