# import  OpenCV library for image and video processing
import  cv2

#import the PIL library for easier image handling
from PIL import Image

#import get_limits function from util.py file, to get color boundaries
from  util import get_limits


# define yellow color in BGR colorspace (OpenCV use BRG instead of RGB)
yellow=[0,255,255]

#to open the camera (0 means the default computer camera)
cap=cv2.VideoCapture(0)

# infinite loop to display each frame from the video
while True:

    # read one frame from the camera: ret: success flag, frame: the actual image
    ret, frame =cap.read()

    # to convert the frame BGR(default in OpenCV) to HSV (better for color detection)
    hsvImage= cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # use function to get the lower and upper HSV boundaries for yellow color
    lowerLimit, upperLimit= get_limits(color=yellow)

    # create a mask that highlights only the yellow color and makes other color black
    mask=cv2.inRange(hsvImage,lowerLimit, upperLimit )

    # convert the mask into a PIL image for easier handling
    mask_ = Image.fromarray(mask)

    # get the bounding box (smallest rectangle) that contains the detected yellow area
    bbox=mask_.getbbox()

    # if yellow color is detected in the frame
    if bbox is not None:

        # extract the bounding box coordinates
        x1, y1, x2, y2 =bbox

        # draw a green rectangle around the detected yellow area on the original frame
        frame=cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),5)

    # Display the frame in a window titled 'Frame'
    cv2.imshow('Frame',frame)

    # if you press the letter q, the episode will stop and the camera will close
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

#close the camera when finished
cap.release()

#Close all windows opened by OpenCV
cv2.destroyAllWindows()