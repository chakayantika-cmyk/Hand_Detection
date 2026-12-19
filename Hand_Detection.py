
import cv2
import mediapipe as mp

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Start webcam
webcam = cv2.VideoCapture(0)

while webcam.isOpened():
    success, img = webcam.read()

    if not success:
        print("Failed to capture webcam image")
        break

    # Convert BGR to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Detect hands
    results = hands.process(img_rgb)

    # Draw hand landmarks
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(
                img,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    # Display webcam feed
    cv2.imshow("Hand Detection", img)

    # Press q to exit
    if cv2.waitKey(5) & 0xFF == ord("q"):
        break

# Release resources
webcam.release()
hands.close()
cv2.destroyAllWindows()
