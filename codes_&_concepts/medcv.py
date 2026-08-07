#----------------------------for drawing the skeletons only on first detected hand---------------------------



import cv2
import mediapipe as mp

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
        for landmark in result.hand_landmarks[0]:

        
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
    

    timestamp += 33

    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


#----------------------------for more than one hand and drawingthe skeletons on every hand---------------------------




"""
import cv2
import mediapipe as mp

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
"""