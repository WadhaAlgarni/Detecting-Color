## Import Numpy library for array operations
import numpy as np
# Import OpenCV library
import cv2

# Define a function to get HSV boundaries for a given color
def get_limits(color):
    # Convert the BGR color list into a Numpy array of type uint8
    c=np.uint8([[color]])

    #convert the given color from BGR to HSV
    hsvC=cv2.cvtColor(c,cv2.COLOR_BGR2HSV)

    #define the lower and upper boundaries
    lowerLimit = hsvC[0][0][0]-10,100,100
    upperLimit = hsvC[0][0][0]-10,255,255

    #convert the limits into Numpy arrays to be used with cv2.inRange
    lowerLimit=np.array(lowerLimit,dtype=np.uint8)
    upperLimit=np.array(upperLimit,dtype=np.uint8)

    #return both limits to be used in the main file
    return lowerLimit, upperLimit