import cv2
from fer import FER

# Initialize emotion detector with MTCNN
detector = FER(mtcnn=True)

# Emotion → Sentiment mapping
emotion_to_sentiment = {
    "happy": "Positive",
    "surprise": "Positive",
    "neutral": "Neutral",
    "sad": "Negative",
    "angry": "Negative",
    "fear": "Negative",
    "disgust": "Negative"
}

# Start webcam
cap = cv2.VideoCapture(0)
print("Press 'q' to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Detect emotions
    results = detector.detect_emotions(frame)

    if results:
        # Take first detected face
        for face in results:
            emotions = face["emotions"]

        # Dominant emotion
        dominant_emotion = max(emotions, key=emotions.get)
        sentiment = emotion_to_sentiment.get(dominant_emotion, "Neutral")
        x, y, w, h = face["box"]

        # Draw rectangle around face
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Display emotion
        cv2.putText(frame,
                    f"Emotion: {dominant_emotion}",
                    (x, y - 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9, (0, 255, 0), 2)

        # Display sentiment
        cv2.putText(frame,
                    f"Sentiment: {sentiment}",
                    (x, y - 5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9, (255, 0, 0), 2)

    else:
        cv2.putText(frame,
                    "No Face Detected",
                    (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 0, 255), 2)

    # Show frame
    cv2.imshow("Face Sentiment Recognition", frame)

    # Exit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
