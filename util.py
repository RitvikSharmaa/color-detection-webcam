import numpy as np
import cv2

def get_limits(color):
    color = np.uint8([[color]])
    hsvColor = cv2.cvtColor(color, cv2.COLOR_BGR2HSV)

    hue = hsvColor[0][0][0]

    lowerLimit = np.array([hue - 10, 100, 100])
    upperLimit = np.array([hue + 10, 255, 255])

    return lowerLimit, upperLimit
