import smtplib
import cv2
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders


class NotificationSystem:

    def __init__(self):

        # Gmail credentials
        self.sender_email = "yg311347@gmail.com"
        self.sender_password = "zqoopejsmkzvrqag"

        self.receiver_email = "yeddulaganesh47@gmail.com"

        # email control
        self.email_count = 0
        self.max_emails = 3
        self.last_email_time = 0
        self.cooldown = 30   # seconds


    def is_violence_detected(self, label, confidence):

        keywords = [
            "fight",
            "attack",
            "weapon",
            "gun",
            "knife",
            "explosion",
            "fire"
        ]

        if any(word in label.lower() for word in keywords) and confidence > 0.20:
            return True

        return False


    # MAIN EMAIL FUNCTION
    def send_email(self, label, confidence, frame=None):

        if self.email_count >= self.max_emails:
            print("⚠️ Email limit reached")
            return

        if time.time() - self.last_email_time < self.cooldown:
            return

        try:

            image_path = None

            # Save detected frame
            if frame is not None:
                image_path = f"detected_{int(time.time())}.jpg"
                cv2.imwrite(image_path, frame)

            msg = MIMEMultipart()

            msg["From"] = self.sender_email
            msg["To"] = self.receiver_email
            msg["Subject"] = "🚨 AI Security Alert"

            body = f"""
Alert detected by AI Monitoring System

Label: {label}
Confidence: {confidence:.2f}

Check attached image for details.
"""

            msg.attach(MIMEText(body, "plain"))

            # Attach image
            if image_path:

                attachment = open(image_path, "rb")

                part = MIMEBase("application", "octet-stream")

                part.set_payload(attachment.read())

                encoders.encode_base64(part)

                part.add_header(
                    "Content-Disposition",
                    f"attachment; filename={image_path}"
                )

                msg.attach(part)

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()

            server.login(self.sender_email, self.sender_password)

            server.sendmail(
                self.sender_email,
                self.receiver_email,
                msg.as_string()
            )

            server.quit()

            self.email_count += 1
            self.last_email_time = time.time()

            print("📧 Email Alert Sent!")

        except Exception as e:

            print("Email Error:", e)


    # OPTIONAL FUNCTION
    def send_notifications(self, label, confidence, frame):

        if self.is_violence_detected(label, confidence):

            self.send_email(label, confidence, frame)