import pyautogui

#-------------------get the screen size-------------------
screen_width, screen_height = pyautogui.size()

#-------------------get the screen coordinates, where the mouse will be moved-------------------
screen_x = int(index_tip.x * screen_width)
screen_y = int(index_tip.y * screen_height)

#-------------------moving cursor--------------------
#-------------------move the mouse to the screen coordinates if only index finger is open-------------------
#-------------------.moveTo() method of pyautogui module is used to move the mouse to the specified screen coordinates-------------------
if only_index_open:
    pyautogui.moveTo(screen_x, screen_y)
    

#-------------------Clicking----------------------
#-------------------.click() method of pyautogui module is used to perform a mouse click at the current mouse position-------------------
#-------------------suppose the person pinching for asecond, andd one second gives 30 frames, for each frame if one click happens, then instead of one click, 30 clicks will happen, so to avoid this problem we will use edge detection or state transition detection, so that only one click will happen when the person pinches and then releases the pinch-------------------

#-------------------edge detection or state transition detection for this problem-------------------
is_pinching = False

distance = calculate_distance(thumb_tip, index_tip)

if distance < PINCH_THRESHOLD:

    if not is_pinching:
        pyautogui.click()
        is_pinching = True

else:
    is_pinching = False
    
    
    



#-------------------Dragging----------------------#

#-------------------.mouseDown() methods of pyautogui module are used to Press the left mouse button--------------------

#-------------------.mouseUp() methods of pyautogui module are used to Release the button--------------------

#-------------------if the person pinches and then moves the hand, then the mouse will be dragged, and when the person releases the pinch, then the mouse will be released-------------------

#-------------------edge detection or state transition detection-------------------
'''before the main while loop '''
is_dragging = False

'''inside the main while loop'''#(Inside the main webcam loop, after you've recognized the drag gesture and calculated screen_x and screen_y)

if drag_gesture:

    if not is_dragging:
        pyautogui.mouseDown()
        is_dragging = True

    pyautogui.moveTo(screen_x, screen_y)

else:

    if is_dragging:
        pyautogui.mouseUp()
        is_dragging = False
        


#-------------------Scrolling----------------------#
#-------------------.scroll() methods of pyautogui module are used to scroll the mouse--------------------
'''before the main while loop'''
previous_y = 0

'''inside the main while loop'''#(Inside the webcam loop, after calculating the cursor position)
current_y = screen_y

if scroll_gesture:

    difference = current_y - previous_y

    if difference > 15:
        pyautogui.scroll(-300)

    elif difference < -15:
        pyautogui.scroll(300)

previous_y = current_y

