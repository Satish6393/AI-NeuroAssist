import cv2
import mediapipe as mp
from modules.blink_detection import calculate_ear
from modules.keyboard import draw_keyboard, keys
from modules.tts import speak
from modules.prediction import predict

# Initialize MediaPipe
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()

# Start camera
cap = cv2.VideoCapture(0)

# Keyboard variables
selected_row = 0
selected_col = 0
text = ""

# Control variables
frame_count = 0
blink_cooldown = 0

BLINK_THRESHOLD = 0.25

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:

            left_eye_points = []
            right_eye_points = []

            for idx in [33, 160, 158, 133, 153, 144]:
                x = int(face_landmarks.landmark[idx].x * w)
                y = int(face_landmarks.landmark[idx].y * h)
                left_eye_points.append((x, y))

            for idx in [362, 385, 387, 263, 373, 380]:
                x = int(face_landmarks.landmark[idx].x * w)
                y = int(face_landmarks.landmark[idx].y * h)
                right_eye_points.append((x, y))

            left_ear = calculate_ear(left_eye_points)
            right_ear = calculate_ear(right_eye_points)
            avg_ear = (left_ear + right_ear) / 2

            # 👁️ Blink detection with cooldown
            if blink_cooldown == 0 and avg_ear < BLINK_THRESHOLD:
                key = keys[selected_row][selected_col]

                if key == "<-":
                    text = text[:-1]
                elif key == "OK":
                    print("Final Text:", text)
                    speak(text) #🔊 Speak the text
                else:
                    if key == "_SPACE_":
                        text += " "
                    else:
                        text += key

                cv2.putText(frame, "SELECTED: " + key, (50, 150),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

                blink_cooldown = 20

    # 🔁 cooldown reduce
    if blink_cooldown > 0:
        blink_cooldown -= 1

    # 🔁 slow keyboard movement
    frame_count += 1
    if frame_count % 15 == 0:
        selected_col += 1

        if selected_col >= len(keys[0]):
            selected_col = 0
            selected_row += 1

        if selected_row >= len(keys):
            selected_row = 0

    current_key = keys[selected_row][selected_col]

    # Draw keyboard
    draw_keyboard(frame, current_key)

    # Show text
    cv2.putText(frame, "Text: " + text, (50, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,255), 2)
    
    # Show prediction
    if len(text) > 0:
        suggestions = predict(text)

        y_pos = 100
        for word in suggestions[:3]:  # top 3
            cv2.putText(frame, word, (50, y_pos),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,0,255), 2)
            y_pos += 30

    cv2.imshow("AI NeuroAssist", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()