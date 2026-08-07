'''
STEP 1
Capture Frame

STEP 2
Flip Frame

STEP 3
Convert to MediaPipe Image

STEP 4
Hand Detection

STEP 5
Draw Skeleton

STEP 6
Extract Important Landmarks

STEP 7
Finger State Detection

STEP 8
Finger Counter

STEP 9
Distance Calculation

STEP 10
Gesture Recognition

STEP 11
Convert Camera Coordinates to Screen Coordinates

STEP 12
Move Mouse

STEP 13
Click

STEP 14
Drag

STEP 15
Scroll

STEP 16
Display Frame'''

import cv2
import mediapipe as mp
import math
import pyautogui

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

cap = cv2.VideoCapture(0) 

timestamp = 0
#---------------------------------------------------------------------------
screen_width, screen_height = pyautogui.size()

PINCH_THRESHOLD = 0.05

is_pinching = False

is_dragging = False

previous_y = 0
#---------------------------------------------------------------------------
def calculate_distance(point1, point2):

    dx = point2.x - point1.x
    dy = point2.y - point1.y

    return math.hypot(dx, dy)

#---------------------------------------------------------------------------



#----------------------------creating the list before while loop because it will save memory and time-----------------
HAND_CONNECTIONS = [
        (0,1), (1,2), (2,3), (3,4),

        (0,5), (5,6), (6,7), (7,8),

        (5,9), (9,10), (10,11), (11,12),

        (9,13), (13,14), (14,15), (15,16),

        (13,17), (17,18), (18,19), (19,20),

        (0,17)
        ]

while True:

    success, frame = cap.read()

    if not success:
        continue

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    )

    result = detector.detect_for_video(
        mp_image,
        timestamp
    )
    
    
    if result.hand_landmarks:
        for hand in result.hand_landmarks:
            for landmark in hand:

                pixel_x = int(landmark.x * frame.shape[1])
                pixel_y = int(landmark.y * frame.shape[0])

                cv2.circle(
                    frame,
                    (pixel_x, pixel_y),
                    5,
                    (0,255,0),
                    -1
                )
            
            

            for start_idx, end_idx in HAND_CONNECTIONS:
                start = hand[start_idx]
                end =   hand[end_idx]
                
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
    

    timestamp += 33

    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()



