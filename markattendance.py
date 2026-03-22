from sklearn.neighbors import KNeighborsClassifier
import cv2
import pickle
import numpy as np
import os
import csv
import time
from datetime import datetime
from win32com.client import Dispatch

# ✅ Text-to-Speech
def speak(text):
    speaker = Dispatch("SAPI.SpVoice")
    speaker.Speak(text)

# ✅ Camera start
video = cv2.VideoCapture(0)

# ✅ Use OpenCV built-in haarcascade (fix path issue)
facedetect = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# ✅ Load data safely
with open('data/names.pkl', 'rb') as w:
    LABELS = pickle.load(w)

with open('data/faces_data.pkl', 'rb') as f:
    FACES = pickle.load(f)

print('Shape of Faces matrix --> ', FACES.shape)

# ✅ Train model
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(FACES, LABELS)

# ✅ Load background safely
imgBackground = cv2.imread("background.png")
if imgBackground is None:
    imgBackground = np.zeros((700, 900, 3), dtype=np.uint8)

# ✅ Ensure Attendance folder exists
if not os.path.exists("Attendance"):
    os.makedirs("Attendance")

COL_NAMES = ['NAME', 'TIME']

while True:
    ret, frame = video.read()
    if not ret:
        print("Camera not working")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = facedetect.detectMultiScale(gray, 1.3, 5)

    attendance = None  # ✅ avoid undefined error

    for (x, y, w, h) in faces:
        crop_img = frame[y:y+h, x:x+w]
        resized_img = cv2.resize(crop_img, (50, 50)).flatten().reshape(1, -1)
        output = knn.predict(resized_img)

        ts = time.time()
        date = datetime.fromtimestamp(ts).strftime("%d-%m-%Y")
        timestamp = datetime.fromtimestamp(ts).strftime("%H:%M-%S")

        exist = os.path.isfile("Attendance/Attendance_" + date + ".csv")

        # ✅ Draw UI
        cv2.rectangle(frame, (x, y), (x+w, y+h), (50, 50, 255), 2)
        cv2.rectangle(frame, (x, y-40), (x+w, y), (50, 50, 255), -1)
        cv2.putText(frame, str(output[0]), (x, y-10),
                    cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 1)

        attendance = [str(output[0]), str(timestamp)]

    # ✅ Background placement safe
    try:
        imgBackground[162:162 + frame.shape[0], 55:55 + frame.shape[1]] = frame
    except:
        imgBackground = frame

    cv2.imshow("Attendance System", imgBackground)

    k = cv2.waitKey(1)

    # ✅ Mark attendance
    if k == ord('0') and attendance is not None:
        speak("Attendance Taken")
        time.sleep(1)
        k='q'

        file_path = "Attendance/Attendance_" + date + ".csv"
        if exist:
            with open(file_path, "a", newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(attendance)
        else:
            with open(file_path, "a", newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(COL_NAMES)
                writer.writerow(attendance)

    # ✅ Quit
    if k == ord('q'):
        break

video.release()
cv2.destroyAllWindows()