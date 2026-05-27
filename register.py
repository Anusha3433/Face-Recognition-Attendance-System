import cv2
import os

# Create dataset folder if not exists
if not os.path.exists("dataset"):
    os.makedirs("dataset")

# Face detector
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Camera open (IMPORTANT: try 0 or 1 if needed)
cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("Camera not detected")
    exit()

# Get student ID
student_id = input("Enter ID: ")

count = 0

while True:
    ret, img = cam.read()

    if not ret or img is None:
        print("Camera frame not working")
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1

        cv2.imwrite(
            f"dataset/User.{student_id}.{count}.jpg",
            gray[y:y+h, x:x+w]
        )

        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

    cv2.imshow("Register Face", img)

    if cv2.waitKey(1) == 27:  # ESC to stop
        break

    if count >= 50:
        break

cam.release()
cv2.destroyAllWindows()