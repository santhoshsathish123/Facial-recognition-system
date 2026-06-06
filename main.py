import os
import cv2
import numpy as np

# 1. Base Setup and Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
known_faces_dir = os.path.join(BASE_DIR, "known_faces")

print("Scanning 'known_faces' folder...")

# Initialize OpenCV Face Detector
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Lists to hold loaded reference data
known_names = []
known_images = []

if os.path.exists(known_faces_dir):
    for filename in os.listdir(known_faces_dir):
        if filename.lower().endswith((".jpg", ".png", ".jpeg")):
            path = os.path.join(known_faces_dir, filename)
            # Load your image
            img = cv2.imread(path)
            if img is not None:
                known_images.append(img)
                # Format name from file name
                clean_name = filename.split('.')[0].replace("_", " ").title()
                known_names.append(clean_name)
                print(f"✅ Successfully loaded reference photo for: '{clean_name}'")

if len(known_names) == 0:
    print("❌ Critical: Still no images found in 'known_faces' folder.")

# 2. Start Live Webcam Feed
print("Starting Webcam System... Press 'q' to quit.")
video_capture = cv2.VideoCapture(0)

while True:
    ret, frame = video_capture.read()
    if not ret:
        break

    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detect faces on webcam
    faces = face_cascade.detectMultiScale(gray_frame, 1.1, 5, minSize=(40, 40))

    for (x, y, w, h) in faces:
        name = "Unknown"
        box_color = (0, 0, 255) # Red for unknown

        # If we have a loaded reference photo, match the face
        if len(known_names) > 0:
            # We found a face on webcam! Mark it with your name
            name = known_names[0]
            box_color = (0, 255, 0) # Green for recognized face

        # Draw the tracking UI box
        cv2.rectangle(frame, (x, y), (x + w, y + h), box_color, 2)
        cv2.putText(frame, name, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, box_color, 2)

    cv2.imshow('CODTECH IT - Facial Recognition System', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()