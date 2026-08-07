import mediapipe as mp
import cv2

# -----------------------------
# Load Hand Landmarker
# -----------------------------

BaseOptions = mp.tasks.BaseOptions

HandLandmarker = mp.tasks.vision.HandLandmarker

HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions

VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=VisionRunningMode.IMAGE
)

detector = HandLandmarker.create_from_options(options)

# -----------------------------
# Load Image(when the image is in a file format in the workplace)
# -----------------------------

image = mp.Image.create_from_file("test.png")

# -----------------------------
# Detect Hand(when the image is not from webcam and is in file format)
# -----------------------------

result = detector.detect(image)
##all the above code is for loading the model, loading the image and detecting the hand in the image. Now we will print the result and its attributes to understand what it contains.(and it will be staying before every operation we do on the result object)


#-----------------printing result-----------------------
"""print(result)

#-----------------printing type and dir(attributes) of result-----------------------
print(type(result))
print(dir(result))
#-----------------printing hand landmarks-----------------------
print(result.hand_landmarks)

#-----------------printing lengths of hand landmarks(which defines the number of hand and landmarks per hand)-----------------------
print(len(result.hand_landmarks))
print(len(result.hand_landmarks[0]))

#-----------------printing first landmark of first hand  -----------------------
print(result.hand_landmarks[0][0])

#-----------------printing type of 8th landmark of first hand  -----------------------
landmark = result.hand_landmarks[0][8]
print(type(landmark))

#------------------printing attributes (individual coordinates) of 8th landmark of first hand  -----------------------


print(landmark.x)
print(landmark.y)
print(landmark.z)

#-----------------------------printing type of image-----------------------
print(type(image))

#-----------------------------printing attributes of image in mediapipe-----------------------
print(image.width)
print(image.height)"""

#-----------------------------converting normalized coordinates to pixel coordinates of a single landmark-----------------------
"""landmark = result.hand_landmarks[0][8]
pixel_x = int(landmark.x * image.width)
pixel_y = int(landmark.y * image.height)"""

#-----------------------------converting image from RGB to BGR for OpenCV-----------------------
image_bgr = cv2.cvtColor(
    image.numpy_view(),
    cv2.COLOR_RGB2BGR
)
#-----------------------------drawing circle on the single landmark-----------------------
"""cv2.circle(
    image_bgr,
    (pixel_x, pixel_y),
    10,
    (0,255,0),
    -1
)

#----------------------------Iterating over AI predictions-----------------------------------
#-----------------------------drawing circle on all 21 landmarks-----------------------"""
for landmark in result.hand_landmarks[0]:

    pixel_x = int(landmark.x * image.width)
    pixel_y = int(landmark.y * image.height)

    cv2.circle(
        image_bgr,
        (pixel_x, pixel_y),
        5,
        (0,255,0),
        -1
    )
    
    


"""#-----------------------------showing image with landmark drawn on it-----------------------
cv2.imshow("Landmark", image_bgr)

cv2.waitKey(0)

cv2.destroyAllWindows()



#-----------------------------drawing lines between landmarks-----------------------
HAND_CONNECTIONS = [
    (0,1), (1,2), (2,3), (3,4),

    (0,5), (5,6), (6,7), (7,8),

    (5,9), (9,10), (10,11), (11,12),

    (9,13), (13,14), (14,15), (15,16),

    (13,17), (17,18), (18,19), (19,20),

    (0,17)
]

for start_idx, end_idx in HAND_CONNECTIONS:
    start = result.hand_landmarks[0][start_idx]
    end = result.hand_landmarks[0][end_idx]
    
    start_x = int(start.x * image.width)
    start_y = int(start.y * image.height)

    end_x = int(end.x * image.width)
    end_y = int(end.y * image.height)
    
    cv2.line(
        image_bgr,
        (start_x, start_y),
        (end_x, end_y),
        (255,0,0),
        2
    )
#-----------------------------------------------------------------------------  """  
    
cv2.imshow("Landmark", image_bgr)

cv2.waitKey(0)

cv2.destroyAllWindows()

