import streamlit as st
import cv2
import numpy as np
from PIL import Image
import tempfile
import os
import time
from model import Model
from datetime import datetime

@st.cache(allow_output_mutation=True)
def get_predictor_model():
    return Model()

model = get_predictor_model()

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
                    
                    try:
                        import smtplib
                        from email.mime.text import MIMEText
                        from email.mime.multipart import MIMEMultipart
                        
                        msg = MIMEMultipart()
                        msg['From'] = "22aids016@acetcbe.edu.in"
                        msg['To'] = "nagakarthik719@gmail.com"
                        msg['Subject'] = f"🚨 VIOLENCE DETECTED: {prediction['label'].title()}"
                        
                        body = f"""
VIOLENCE DETECTION ALERT

⚠️ Detection: {prediction['label'].title()}
📊 Confidence: {prediction['confidence']:.2f}
🕐 Time: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
📍 Location: Real-time Monitoring

This is an automated alert from the Violence Detection System.
Please take appropriate action immediately.

---
System Status: Active
Detection Threshold: 0.25
"""
                        
                        msg.attach(MIMEText(body, 'plain'))
                        
                        # Try Gmail SMTP first
                        try:
                            server = smtplib.SMTP('smtp.gmail.com', 587)
                            server.starttls()
                            server.login("22aids016@acetcbe.edu.in", "9848147422")
                            server.send_message(msg)
                            server.quit()
                            print("📧 Gmail SMTP alert sent successfully!")
                        except Exception as gmail_error:
                            print(f"Gmail SMTP failed: {gmail_error}")
                            
                            # Try Gmail SSL
                            try:
                                server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
                                server.login("22aids016@acetcbe.edu.in", "9848147422")
                                server.send_message(msg)
                                server.quit()
                                print("📧 Gmail SSL alert sent successfully!")
                            except Exception as gmail_ssl_error:
                                print(f"Gmail SSL failed: {gmail_ssl_error}")
                                
                                # Try Outlook
                                try:
                                    server = smtplib.SMTP('smtp-mail.outlook.com', 587)
                                    server.starttls()
                                    server.login("22aids016@acetcbe.edu.in", "9848147422")
                                    server.send_message(msg)
                                    server.quit()
                                    print("📧 Outlook alert sent successfully!")
                                except Exception as outlook_error:
                                    print(f"Outlook failed: {outlook_error}")
                                    print("❌ All email methods failed")
                        
                    except Exception as email_error:
                        print(f"❌ Email error: {email_error}")
                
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
            
            try:
                import smtplib
                from email.mime.text import MIMEText
                from email.mime.multipart import MIMEMultipart
                
                msg = MIMEMultipart()
                msg['From'] = "22aids016@acetcbe.edu.in"
                msg['To'] = "nagakarthik719@gmail.com"
                msg['Subject'] = f"🚨 VIOLENCE DETECTED: {prediction['label'].title()}"
                
                body = f"""
VIOLENCE DETECTION ALERT

⚠️ Detection: {prediction['label'].title()}
📊 Confidence: {prediction['confidence']:.2f}
🕐 Time: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
📍 Location: Real-time Monitoring

This is an automated alert from the Violence Detection System.
Please take appropriate action immediately.

---
System Status: Active
Detection Threshold: 0.25
"""
                
                msg.attach(MIMEText(body, 'plain'))
                
                # Try Gmail SMTP first
                try:
                    server = smtplib.SMTP('smtp.gmail.com', 587)
                    server.starttls()
                    server.login("22aids016@acetcbe.edu.in", "9848147422")
                    server.send_message(msg)
                    server.quit()
                    print("📧 Gmail SMTP alert sent successfully!")
                except Exception as gmail_error:
                    print(f"Gmail SMTP failed: {gmail_error}")
                    
                    # Try Gmail SSL
                    try:
                        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
                        server.login("22aids016@acetcbe.edu.in", "9848147422")
                        server.send_message(msg)
                        server.quit()
                        print("📧 Gmail SSL alert sent successfully!")
                    except Exception as gmail_ssl_error:
                        print(f"Gmail SSL failed: {gmail_ssl_error}")
                        
                        # Try Outlook
                        try:
                            server = smtplib.SMTP('smtp-mail.outlook.com', 587)
                            server.starttls()
                            server.login("22aids016@acetcbe.edu.in", "9848147422")
                            server.send_message(msg)
                            server.quit()
                            print("📧 Outlook alert sent successfully!")
                        except Exception as outlook_error:
                            print(f"Outlook failed: {outlook_error}")
                            print("❌ All email methods failed")
                
            except Exception as email_error:
                print(f"❌ Email error: {email_error}")
        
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
    st.write("For real-time webcam analysis, use the command line script:")
    st.code("""
# Silent webcam monitoring
python realtime_analysis.py --source 0

# Test notifications
python realtime_analysis.py --test-notifications
    """)
    
    st.markdown("""
    ### Webcam Analysis Instructions:
    
    1. **Run from terminal**: `python realtime_analysis.py --source 0`
    2. **Controls**:
       - Press 'q' to quit
       - Press 's' to save current frame
    3. **Performance**: Adjust `--frame-skip` parameter for better performance
    4. **Video file**: Replace `0` with video file path to analyze recorded video
    """)
