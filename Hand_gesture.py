import cv2
import mediapipe as mp
import webbrowser
import time

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.5)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

consent_active = False
consent_start_time = None
last_request_time = 0
REQUEST_DELAY = 10
palm_hold_time = 2
fist_hold_time = 2
palm_start_time = None
fist_start_time = None

def detect_gesture(landmarks):
    thumb_tip = landmarks[4]
    thumb_base = landmarks[1]
    index_tip = landmarks[8]
    index_base = landmarks[5]
    middle_tip = landmarks[12]
    middle_base = landmarks[9]
    ring_tip = landmarks[16]
    ring_base = landmarks[13]
    pinky_tip = landmarks[20]
    pinky_base = landmarks[17]

    if (thumb_tip.y < thumb_base.y and abs(thumb_tip.x - thumb_base.x) > 0.1 and index_tip.y > index_base.y 
        and middle_tip.y > middle_base.y and ring_tip.y > ring_base.y and pinky_tip.y > pinky_base.y):
        return "Thumbs Up"
    elif (index_tip.y > index_base.y and middle_tip.y > middle_base.y and ring_tip.y > ring_base.y 
          and pinky_tip.y > pinky_base.y):
        return "Fist"
    elif (index_tip.y < index_base.y and middle_tip.y < middle_base.y and ring_tip.y < ring_base.y 
          and pinky_tip.y < pinky_base.y):
        return "Palm Open"

    finger_gestures = []
    if thumb_tip.y < thumb_base.y and abs(thumb_tip.x - thumb_base.x) > 0.1:
        finger_gestures.append("Thumb")
    if index_tip.y < index_base.y:
        finger_gestures.append("Index")
    if middle_tip.y < middle_base.y:
        finger_gestures.append("Middle")
    if ring_tip.y < ring_base.y:
        finger_gestures.append("Ring")
    if pinky_tip.y < pinky_base.y:
        finger_gestures.append("Pinky")
    if finger_gestures:
        return ", ".join(finger_gestures)

    return "Unknown"

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    right_hand_text = ""
    left_hand_text = ""

    if results.multi_hand_landmarks:
        for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            gesture = detect_gesture(hand_landmarks.landmark)
            hand_type = "Right Hand" if handedness.classification[0].label == 'Right' else "Left Hand"

            if hand_type == "Right Hand":
                right_hand_text = f"{hand_type}: {gesture}"
            else:
                left_hand_text = f"{hand_type}: {gesture}"

            current_time = time.time()
            if gesture == "Fist" and fist_start_time is None:
                fist_start_time = current_time
            elif gesture == "Fist" and current_time - fist_start_time >= fist_hold_time and not consent_active:
                consent_active = True
                consent_start_time = current_time
                print("Jarvis says 'Youtube?' Show Palm if yes ")
                cv2.namedWindow("Wanna?", cv2.WINDOW_NORMAL)
                consent_frame = cv2.putText(frame, "Request: Show Palm to Agree", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2, cv2.LINE_AA)
                cv2.imshow("Wanna?", consent_frame)
                cv2.waitKey(1)



            if consent_active and gesture == "Palm Open":
                if palm_start_time is None:
                    palm_start_time = current_time
                elif current_time - palm_start_time >= palm_hold_time:
                    webbrowser.open("https://www.youtube.com/watch?v=Ro9rp9Ra95c")
                    consent_active = False
                    print("Jarvis Open Youtube")
                    cv2.destroyWindow("Wanna?")
            elif gesture != "Palm Open" and palm_start_time is not None:
                palm_start_time = None
            elif gesture != "Fist" and fist_start_time is not None:
                fist_start_time = None

    if consent_active and time.time() - consent_start_time > 5:
        consent_active = False
        print("Jarvis out")
        cv2.destroyWindow("Wanna?")

    y_offset = 30
    if right_hand_text:
        cv2.putText(frame, right_hand_text, (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1, cv2.LINE_AA)
        y_offset += 20
    if left_hand_text:
        cv2.putText(frame, left_hand_text, (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1, cv2.LINE_AA)

    cv2.imshow("Jarvis Type Shi v1.5", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()




