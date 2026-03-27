import streamlit as st
import cv2
import numpy as np
from PIL import Image
import tempfile
import os
import time
from model import Model
from datetime import datetime
from notifications import NotificationSystem

@st.cache_resource
def get_predictor_model():
    return Model()

model = get_predictor_model()
notifier = NotificationSystem()

def process_video_frame(frame, model):
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    prediction = model.predict(image=rgb_frame)
    return prediction

def analyze_uploaded_video(video_file, model):
    with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as tmp_file:
        tmp_file.write(video_file.read())
        video_path = tmp_file.name
    
    try:
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            st.error("Could not open video file")
            return
        
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        video_placeholder = st.empty()
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            if frame_count % 5 == 0:
                prediction = process_video_frame(frame, model)
                
                if any(keyword in prediction['label'].lower() 
                       for keyword in ['fight', 'violence', 'fire', 'crash', 'attack']):
                    
                    # Send notifications silently
                    notification_sent = notifier.send_notifications(
                        prediction['label'], 
                        prediction['confidence']
                    )
                    
                    if notification_sent:
                        st.info("📧 Notifications sent successfully")
                
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                video_placeholder.image(frame_rgb, channels="RGB")
            
            progress = frame_count / total_frames
            progress_bar.progress(progress)
            status_text.text(f"Processing frame {frame_count}/{total_frames}")
            
            time.sleep(0.01)
        
        cap.release()
        
        st.success("Video processing completed successfully")
        
    finally:
        if os.path.exists(video_path):
            os.unlink(video_path)


tab1, tab2, tab3 = st.tabs(["Image Analysis", "Video Upload", "Real-time Webcam"])

with tab1:
    st.header("Image Analysis")
    uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png'])
    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert('RGB')
        image = np.array(image)
        
        prediction = model.predict(image=image)
        
        if any(keyword in prediction['label'].lower() 
               for keyword in ['fight', 'violence', 'fire', 'crash', 'attack']):
            
            # Send notifications silently
            notification_sent = notifier.send_notifications(
                prediction['label'], 
                prediction['confidence']
            )
            
            if notification_sent:
                st.info("📧 Notifications sent successfully")
        
        st.write('Image processed successfully')
        st.write('Original Image')
        if len(image.shape) == 3:
            cv_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        st.image(image)

with tab2:
    st.header("Video Upload Analysis")
    uploaded_video = st.file_uploader("Choose a video file...", type=['mp4', 'avi', 'mov', 'mkv'])
    
    if uploaded_video is not None:
        st.write("Analyzing video... This may take a while.")
        analyze_uploaded_video(uploaded_video, model)

with tab3:
    st.header("Real-time Webcam Analysis")
    
    # Add start button for direct webcam launch
    if st.button("🚀 Start Webcam", type="primary"):
        st.write("🎥 Starting webcam...")
        st.info("Webcam is starting in a new window. Press 'q' to stop monitoring.")
        
        # Launch webcam directly
        import subprocess
        import sys
        try:
            # Run realtime_analysis.py in a new process
            subprocess.Popen([sys.executable, "realtime_analysis.py", "--source", "0"], 
                          cwd=os.getcwd())
            st.success("✅ Webcam started successfully!")
            st.warning("⚠️ Close this tab to continue using the webcam. The webcam will run in the background.")
        except Exception as e:
            st.error(f"❌ Failed to start webcam: {e}")
