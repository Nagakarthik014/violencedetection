import streamlit as st
import cv2
import numpy as np
from PIL import Image
import tempfile
import os

from model import Model
from notifications import NotificationSystem

# -------------------------------
# Streamlit Page Config
# -------------------------------
st.set_page_config(
    page_title="Violence Detection System",
    page_icon="🚨",
    layout="wide"
)

# -------------------------------
# Violence Keywords
# -------------------------------
VIOLENCE_KEYWORDS = [
    "fight",
    "violence",
    "fire",
    "crash",
    "attack",
    "weapon",
    "explosion"
]

# -------------------------------
# Load Model
# -------------------------------
@st.cache_resource
def get_predictor_model():
    return Model()

model = get_predictor_model()

# -------------------------------
# Notification System
# -------------------------------
notifier = NotificationSystem()

# -------------------------------
# Email Alert Function
# -------------------------------
sent_alerts = set()

def send_email_alert(label, confidence, frame=None):

    key = f"{label}_{int(confidence*100)}"

    if key in sent_alerts:
        return

    try:
        sent_alerts.add(key)

        notifier.send_email(label, confidence, frame)

        st.warning("🚨 Alert Email Sent!")

    except Exception as e:
        st.error(f"Email Error: {e}")

# -------------------------------
# Process Frame
# -------------------------------
def process_video_frame(frame):

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    rgb_frame = cv2.resize(rgb_frame, (224,224))

    prediction = model.predict(image=rgb_frame)

    return prediction

# -------------------------------
# Analyze Uploaded Video
# -------------------------------
def analyze_uploaded_video(video_file):

    tfile = tempfile.NamedTemporaryFile(delete=False)

    tfile.write(video_file.read())

    cap = cv2.VideoCapture(tfile.name)

    frame_count = 0

    stframe = st.image([])

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        if frame_count % 15 == 0:

            prediction = process_video_frame(frame)

            label = prediction["label"]
            confidence = prediction["confidence"]

            cv2.putText(
                frame,
                f"{label} ({confidence:.2f})",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,0,255),
                2
            )

            if any(keyword in label.lower() for keyword in VIOLENCE_KEYWORDS) and confidence > 0.20:

                send_email_alert(label, confidence, frame)

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        stframe.image(frame_rgb)

    cap.release()

    if os.path.exists(tfile.name):
        os.unlink(tfile.name)

# -------------------------------
# Streamlit UI
# -------------------------------
st.title("🚨 AI Violence Detection System")

tab1, tab2, tab3 = st.tabs([
    "Image Detection",
    "Video Detection",
    "Live Webcam"
])

# -------------------------------
# Image Detection
# -------------------------------
with tab1:

    st.header("Upload Image")

    uploaded_file = st.file_uploader("Choose an image", type=["jpg","png","jpeg"])

    if uploaded_file is not None:

        image = Image.open(uploaded_file)

        st.image(image, caption="Uploaded Image")

        img_array = np.array(image)

        prediction = model.predict(image=img_array)

        label = prediction["label"]

        confidence = prediction["confidence"]

        st.success(f"Prediction: {label}")

        st.info(f"Confidence: {confidence:.2f}")

        if any(keyword in label.lower() for keyword in VIOLENCE_KEYWORDS) and confidence > 0.20:

            send_email_alert(label, confidence, img_array)

# -------------------------------
# Video Detection
# -------------------------------
with tab2:

    st.header("Upload Video")

    video_file = st.file_uploader("Upload Video", type=["mp4","avi","mov"])

    if video_file is not None:

        st.video(video_file)

        if st.button("Start Video Analysis"):

            analyze_uploaded_video(video_file)

# -------------------------------
# Live Webcam Detection
# -------------------------------
with tab3:

    st.header("Live Webcam Detection")

    run = st.checkbox("Start Webcam")

    FRAME_WINDOW = st.image([])

    if run:

        camera = cv2.VideoCapture(0)

        frame_count = 0

        while run:

            ret, frame = camera.read()

            if not ret:
                st.error("Camera Error")
                break

            frame_count += 1

            if frame_count % 5 == 0:

                prediction = process_video_frame(frame)

                label = prediction["label"]

                confidence = prediction["confidence"]

                cv2.putText(
                    frame,
                    f"{label} ({confidence:.2f})",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,0),
                    2
                )

                if any(keyword in label.lower() for keyword in VIOLENCE_KEYWORDS) and confidence > 0.20:

                    send_email_alert(label, confidence, frame)

            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            FRAME_WINDOW.image(frame_rgb)

        camera.release()

    else:
        st.info("Webcam stopped.")