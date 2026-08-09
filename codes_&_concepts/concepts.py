"""MediaPipe Model
        ✅

Image Object
        ✅

Detector
        ✅

Result Object
        ✅

Hand Object
        ✅

Landmark Object
        ✅

Normalized Coordinates
        ✅

Pixel Coordinates
        ✅

Drawing Landmarks
        ✅
        
Draw Skeleton 
        ✅
"""

import cv2
import mediapipe as mp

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
    running_mode=VisionRunningMode.VIDEO,
    num_hands=2
)

detector = HandLandmarker.create_from_options(options)

#----------------------------opening webcam-----------------
cap = cv2.VideoCapture(0)

timestamp = 0

while True:
    
#----------------------------reading frame from webcam-----------------
    success, frame = cap.read()
    
#----------------------------flipping the frame horizontally-----------------
    frame = cv2.flip(frame, 1)

#----------------------------checking if frame is read successfully-----------------
    if not success:
        continue


#----------------------------getting the height and width of the frame-----------------
    height, width, _ = frame.shape
#----------------------------converting webcam frame to mediapipe image(it can be said that this is the format that mediapipe expects, loading like this)(when the image is not in file format and got from webcam)-----------------
    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    )


#----------------------------detecting hand in the image(when the image is from webcam)-----------------
    result = detector.detect_for_video(
        mp_image,
        timestamp
    )


#----------------------------printing the number of hands detected in the image-----------------
    print(len(result.hand_landmarks))
    
#----------------------------checking if result,hand_landmarks list is not empty (any hand is detected in the image)-----------------
    if result.hand_landmarks:
#----------------------------extracting the landmarks' coordinates and drawing them on the frame-----------------            
        for landmark in result.hand_landmarks[0]:
        
            pixel_x = int(landmark.x * frame.shape[1])
            pixel_y = int(landmark.y * frame.shape[0])
            #the above two lines can be written as pixel_x = int(landmark.x * width) and pixel_y = int(landmark.y * height) because we have already extracted the height and width of the frame above using height, width, _ = frame.shape .

            cv2.circle(
                frame,
                (pixel_x, pixel_y),
                5,
                (0,255,0),
                -1
        )

    #----------------------------drawing lines between landmarks on frame----------------- 
    #---------------------------- in real time we have to create only the list(HAND_CONNECTIONS) before while loop because it will save memory and time-----------------   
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
            
            start_x = int(start.x * frame.shape[1])
            start_y = int(start.y * frame.shape[0])

            end_x = int(end.x * frame.shape[1])
            end_y = int(end.y * frame.shape[0])
            
            cv2.line(
                frame,
                (start_x, start_y),
                (end_x, end_y),
                (255,0,0),
                2
            ) 
        
#----------------------------showing the frame with landmarks drawn on it-----------------           
    timestamp += 33

    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


#----------------------------method to know if a finger is open or closed-----------------
#----------------------------here we are checking if the tip of the finger is above the pip joint of the finger, if it is above then the finger is open otherwise it is closed-----------------
if tip.y < pip.y:
    finger_open = True


#----------------------------counting the number of fingers raised(method 1)-----------------

#----------------------------here Thumb, Index,..,Pinky- these will  give True or False based on the condition mentioned in the list-----------------
finger_states = [
    "Thumb": result.hand_landmarks[0][4].y < result.hand_landmarks[0][3].y,
    "Index": result.hand_landmarks[0][8].y < result.hand_landmarks[0][6].y,
    "Middle": result.hand_landmarks[0][12].y < result.hand_landmarks[0][10].y,
    "Ring": result.hand_landmarks[0][16].y < result.hand_landmarks[0][14].y,
    "Pinky": result.hand_landmarks[0][20].y < result.hand_landmarks[0][18].y
]
count = 0

for state in finger_states:
    if state:
        count += 1

print(f"Number of fingers raised: {count}")

#----------------------------extracting the coordinates of the landmarks of the hand-----------------
thumb_tip = hand[4]

index_tip = hand[8]

middle_tip = hand[12]

ring_tip = hand[16]

pinky_tip = hand[20]

index_pip = hand[6]

middle_pip = hand[10]

ring_pip = hand[14]

pinky_pip = hand[18]

#--------------------------Finger State Detection ------------------
index_open = index_tip.y < index_pip.y

middle_open = middle_tip.y < middle_pip.y

ring_open = ring_tip.y < ring_pip.y

pinky_open = pinky_tip.y < pinky_pip.y

                      """or"""
#----------------------------counting the number of fingers raised(method 2)-----------------

finger_states = [
    "Thumb": result.hand_landmarks[0][4].y < result.hand_landmarks[0][3].y,
    "Index": result.hand_landmarks[0][8].y < result.hand_landmarks[0][6].y,
    "Middle": result.hand_landmarks[0][12].y < result.hand_landmarks[0][10].y,
    "Ring": result.hand_landmarks[0][16].y < result.hand_landmarks[0][14].y,
    "Pinky": result.hand_landmarks[0][20].y < result.hand_landmarks[0][18].y
]
#since python can consider True as 1 and False as 0, we can use sum() function to count the number of fingers raised.
count = sum(finger_states)
print(f"Number of fingers raised: {count}")



#----------------------------method to calculate the distance between two landmarks points-----------------
import math 

def calculate_distance(point1, point2):
    
    """Calculate the Euclidean distance between two MediaPipe landmarks."""
   

    dx = point2.x - point1.x
    dy = point2.y - point1.y

    distance = math.sqrt(dx**2 + dy**2)

    return distance
                 
                 """or"""
    def calculate_distance(point1, point2):

    dx = point2.x - point1.x
    dy = point2.y - point1.y

    return math.hypot(dx, dy)             


#----------------------------calculating the distance between thumb_tip and index_tip and to check pinch gesture-----------------
thumb_tip = hand_landmarks[4]
index_tip = hand_landmarks[8]

distance = calculate_distance(thumb_tip, index_tip)
print(distance)

PINCH_THRESHOLD = 0.05

if distance < PINCH_THRESHOLD:
    print("Pinch Detected")
else:
    print("No Pinch")
    
    
    
    
    
# converting normalized coordinates to screen coordinates
screen_width, screen_height = pyautogui.size()

ScreenX  =  NormalizedX * ScreenWidth
ScreenY  =  NormalizedY * ScreenHeight



