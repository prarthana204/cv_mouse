# Virtual Mouse Using Hand Gestures

A computer vision project that uses hand tracking and predefined hand gestures to control basic mouse actions without physically using a mouse.

The project uses **OpenCV** to capture webcam frames, **MediaPipe Hand Landmarker** to detect and track hand landmarks, and **PyAutoGUI** to perform mouse actions.

## Current Project Status

The project currently implements the following workflow:

1. Capture frames from the webcam.
2. Flip the camera frame horizontally.
3. Convert the frame into an RGB MediaPipe image.
4. Detect hands using MediaPipe Hand Landmarker.
5. Draw hand landmarks and hand connections on the frame.
6. Extract important finger landmarks.
7. Detect whether the index, middle, ring, and pinky fingers are raised.
8. Count the raised fingers.
9. Calculate the distance between the thumb tip and index finger tip.
10. Recognize the implemented gestures.
11. Convert normalized hand coordinates into screen coordinates.
12. Move the mouse cursor.
13. Perform a left click.
14. Perform drag-and-drop mouse-button actions.
15. Perform scrolling actions.
16. Display the processed webcam frame.

## Technologies Used

| Technology / Library | Purpose |
|---|---|
| Python | Main programming language and application logic |
| OpenCV (`cv2`) | Webcam access, frame processing, color conversion, drawing and display |
| MediaPipe | Hand detection and 21-landmark tracking |
| PyAutoGUI | Mouse movement, clicking, dragging and scrolling |
| `math` | Distance calculation between hand landmarks |

## Project Structure

```text
cv_mouse/
│
├── codes_&_concepts/
│   ├── hand_landmarker.task
│   └── mouse.py
│
├── venv312/
│
└── README.md
```

- `mouse.py` contains the main Virtual Mouse implementation.
- `hand_landmarker.task` is the MediaPipe hand landmark model asset used for hand detection and tracking.
- `venv312/` is the local Python virtual environment. It is not required to be uploaded to GitHub; each user can create their own environment.
- `README.md` explains the project, setup and current implementation.

## Requirements

- Python 3.12 (the project was set up using a Python 3.12 virtual environment).
- A working webcam.
- A computer with a graphical desktop session, since PyAutoGUI controls the system mouse.
- The Python libraries listed below.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd cv_mouse
```

Replace `<YOUR_GITHUB_REPOSITORY_URL>` with the HTTPS or SSH URL of your GitHub repository.

### 2. Create and activate a virtual environment

On Windows:

```bash
py -3.12 -m venv venv312
venv312\Scripts\activate
```

### 3. Install the required libraries

```bash
python -m pip install opencv-python mediapipe pyautogui
```

The `math` module is part of Python's standard library, so it does not need to be installed separately.

### 4. Run the project

The model path in the current code is:

```python
model_asset_path="hand_landmarker.task"
```

Therefore, run the script from the `codes_&_concepts` directory, where both `mouse.py` and `hand_landmarker.task` are located.

```bash
cd codes_&_concepts
python mouse.py
```

Make sure your webcam is connected and available.

## Implemented Gesture Controls

The current code uses the following gesture conditions:

| Hand gesture | Mouse action |
|---|---|
| Only the index finger is raised (among the four fingers checked) | Move the cursor |
| Thumb tip and index finger tip come close together | Left click |
| Index and middle fingers are raised, while ring and pinky fingers are not | Start dragging / hold the mouse button |
| Index, middle and ring fingers are raised, while the pinky is not | Scroll |

**Note:** The gesture conditions are based on landmark positions in the current implementation. The finger counter is calculated, but the mouse actions use separate gesture conditions rather than the counter.

## How It Works

```text
Webcam
   |
   v
Capture Frame using OpenCV
   |
   v
Flip Frame
   |
   v
Convert BGR Frame to RGB
   |
   v
MediaPipe Hand Landmarker
   |
   v
Detect Hand and Extract 21 Landmarks
   |
   v
Draw Hand Skeleton
   |
   v
Detect Finger States
   |
   v
Calculate Finger Distance
   |
   v
Recognize Gesture
   |
   +-------------------+-------------------+
   |                   |                   |
   v                   v                   v
Cursor Movement     Left Click         Drag / Scroll
   |                   |                   |
   +-------------------+-------------------+
                       |
                       v
             Display Processed Frame
                       |
                       v
                 Next Frame
```

The application repeats this process for each webcam frame until the user exits.

## Exit the Application

Press **`q`** while the webcam display window is active to stop the program and close the camera window.

## Current Scope

This README describes the functionality implemented in the current version of the project. It does not claim additional functionality such as right-click support, cursor smoothing, a graphical settings interface, or configurable gesture controls.

## Author

**Prarthana**

GitHub: <YOUR_GITHUB_PROFILE_URL>

LinkedIn: <YOUR_LINKEDIN_PROFILE_URL>
