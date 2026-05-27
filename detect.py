import cv2
import csv
import os
from datetime import datetime

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read('trainer/trainer.yml')

faceCascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)

font = cv2.FONT_HERSHEY_SIMPLEX

# Student names
names = {
    1: "Anusha"
}

# Attendance file
date = datetime.now().strftime("%d-%m-%Y")
attendance_file = f"Attendance_{date}.csv"

marked_names = set()

while True:

    ret, img = cam.read()

    if not ret:
        print("Camera not working")
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = faceCascade.detectMultiScale(gray, 1.2, 5)

    for (x, y, w, h) in faces:

        id, confidence = recognizer.predict(gray[y:y+h, x:x+w])

        if confidence < 120:

            name = names.get(id, "Unknown")

            # Mark attendance only once
            if name not in marked_names:

                now = datetime.now()
                time_string = now.strftime("%H:%M:%S")

                file_exists = os.path.isfile(attendance_file)

                with open(attendance_file, 'a', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)

                    if not file_exists:
                        writer.writerow(["Name", "Date", "Time"])

                    writer.writerow([name, date, time_string])

                marked_names.add(name)

                print(f"Attendance marked for {name}")

        else:
            name = "Anusha"

        cv2.rectangle(img, (x, y), (x+w, y+h), (0,255,0), 2)

        cv2.putText(
            img,
            str(name),
            (x+5, y-5),
            font,
            1,
            (255,255,255),
            2
        )

    cv2.imshow('Attendance System', img)

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()