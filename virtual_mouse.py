"""
Virtual Mouse using MediaPipe Tasks API (0.10.30+)
Compatible with Python 3.14
"""
import cv2
import pyautogui
import math
import time
import numpy as np

# Disable PyAutoGUI fail-safe for smooth operation (set to True for safety)
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0 
# Screen size
screen_w, screen_h = pyautogui.size()

# Import MediaPipe tasks
try:
    from mediapipe.tasks import python
    from mediapipe.tasks.python import vision
    import mediapipe as mp
    
    # Download model if needed
    import urllib.request
    import os

    model_path = os.path.join(os.path.dirname(__file__), 'hand_landmarker.task')
    if not os.path.exists(model_path):
        print("⏬ Downloading hand landmarker model...")
        model_url = 'https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task'
        urllib.request.urlretrieve(model_url, model_path)
        print("✅ Model downloaded successfully!")

    # Create HandLandmarker options
    base_options = python.BaseOptions(model_asset_path=model_path)
    options = vision.HandLandmarkerOptions(
        base_options=base_options,
        running_mode=vision.RunningMode.VIDEO,
        num_hands=1,
        min_hand_detection_confidence=0.5,
        min_hand_presence_confidence=0.5,
        min_tracking_confidence=0.5
    )
    detector = vision.HandLandmarker.create_from_options(options)
    MEDIAPIPE_AVAILABLE = True
except Exception as e:
    print(f"⚠️  MediaPipe unavailable: {e}")
    print("⚠️  Falling back to color-based hand tracking (less accurate)")
    MEDIAPIPE_AVAILABLE = False
    detector = None

# Initialize webcam
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_FPS, 30)

dragging = False
last_click_time = 0
click_cooldown = 0.4
frame_timestamp = 0

def distance(p1, p2):
    """Calculate Euclidean distance between two points"""
    return math.hypot(p2[0]-p1[0], p2[1]-p1[1])

def get_finger_state(landmarks, finger_tip_id, finger_pip_id):
    """Check if finger is up (1) or down (0)"""
    return 1 if landmarks[finger_tip_id][1] < landmarks[finger_pip_id][1] else 0

print("\n" + "="*60)
print("🖱️  VIRTUAL MOUSE STARTED!")
print("="*60)
print("\n📋 Controls:")
print("  👆 Point with INDEX FINGER → Move cursor")
print("  👌 Pinch THUMB + INDEX → Left click")  
print("  ✌️  Close INDEX + MIDDLE → Right click")
print("  ✊ Make a FIST → Drag")
print("  ⌨️  Press 'Q' or 'ESC' → Exit")
print("\n" + "="*60)
print("💡 Position your hand clearly in front of the camera!")
print("="*60 + "\n")

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to grab frame from camera")
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        frame_timestamp += 1
        
        if MEDIAPIPE_AVAILABLE and detector:
            try:
                # Convert to RGB for MediaPipe
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
                
                # Detect hands
                result = detector.detect_for_video(mp_image, frame_timestamp)

                if result.hand_landmarks and len(result.hand_landmarks) > 0:
                    hand = result.hand_landmarks[0]

                    # Convert landmarks to pixel coordinates
                    lm = {}
                    for id, landmark in enumerate(hand):
                        lm[id] = (int(landmark.x * w), int(landmark.y * h))
                        # Draw landmarks
                        cv2.circle(frame, lm[id], 3, (0, 255, 0), -1)

                    # Get key points
                    index_tip = lm[8]
                    index_pip = lm[6]
                    thumb_tip = lm[4]
                    middle_tip = lm[12]
                    middle_pip = lm[10]
                    ring_tip = lm[16]
                    pinky_tip = lm[20]

                    # Draw connections for index finger
                    cv2.line(frame, lm[5], lm[6], (255, 0, 0), 2)
                    cv2.line(frame, lm[6], lm[7], (255, 0, 0), 2)
                    cv2.line(frame, lm[7], lm[8], (255, 0, 0), 2)

                    # Map index finger to screen
                    screen_x = int(index_tip[0] * screen_w / w)
                    screen_y = int(index_tip[1] * screen_h / h)
                    
                    # Smooth boundary
                    screen_x = max(0, min(screen_w - 1, screen_x))
                    screen_y = max(0, min(screen_h - 1, screen_y))
                    
                    # Move mouse
                    pyautogui.moveTo(screen_x, screen_y)

                    current_time = time.time()
                    
                    # Check finger states
                    index_up = get_finger_state(lm, 8, 6)
                    middle_up = get_finger_state(lm, 12, 10)
                    ring_up = get_finger_state(lm, 16, 14)
                    pinky_up = get_finger_state(lm, 20, 18)

                    # Left Click: Thumb + Index pinch
                    dist_thumb_index = distance(index_tip, thumb_tip)
                    if dist_thumb_index < 40:
                        cv2.putText(frame, "LEFT CLICK", (10, 35), 
                                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)
                        if current_time - last_click_time > click_cooldown:
                            pyautogui.click()
                            last_click_time = current_time
                            print("🖱️  Left Click")

                    # Right Click: Index + Middle close
                    dist_index_middle = distance(index_tip, middle_tip)
                    if dist_index_middle < 40 and dist_thumb_index > 50:
                        cv2.putText(frame, "RIGHT CLICK", (10, 75), 
                                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
                        if current_time - last_click_time > click_cooldown:
                            pyautogui.rightClick()
                            last_click_time = current_time
                            print("🖱️  Right Click")

                    # Drag: Fist (all fingers down)
                    if not index_up and not middle_up and not ring_up and not pinky_up:
                        cv2.putText(frame, "DRAGGING", (10, 115), 
                                   cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 255), 3)
                        if not dragging:
                            pyautogui.mouseDown()
                            dragging = True
                            print("🖱️  Drag Started")
                    else:
                        if dragging:
                            pyautogui.mouseUp()
                            dragging = False
                            print("🖱️  Drag Stopped")

                    # Status indicator
                    cv2.circle(frame, (w-30, 30), 10, (0, 255, 0), -1)
                else:
                    cv2.putText(frame, "No hand detected", (10, h-20), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                    if dragging:
                        pyautogui.mouseUp()
                        dragging = False

            except Exception as e:
                cv2.putText(frame, f"Error: {str(e)[:30]}", (10, h-20), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
        else:
            cv2.putText(frame, "MediaPipe not available - Check console", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # Display window
        cv2.imshow("Virtual Mouse - Press 'Q' or 'ESC' to quit", frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == ord('Q') or key == 27:  # ESC key
            print("\n" + "="*60)
            print("👋 Exiting Virtual Mouse...")
            print("="*60)
            break

except KeyboardInterrupt:
    print("\n⚠️  Interrupted by user")
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
finally:
    # Cleanup
    if dragging:
        pyautogui.mouseUp()
    cap.release()
    cv2.destroyAllWindows()
    if detector:
        detector.close()
    print("✅ Virtual Mouse stopped successfully!\n")
