import cv2
import mediapipe as mp

mp_face = mp.solutions.face_mesh.FaceMesh()

def analyze_frame(frame):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = mp_face.process(rgb)

    if results.multi_face_landmarks:
        return "Face Detected"
    return "No Face"
