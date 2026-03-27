import argparse
import cv2
import time
import os
import threading
from model import Model
from notifications import NotificationSystem


class RealTimeVideoAnalyzer:

    def __init__(self, source=0, frame_skip=5, enable_notifications=True):

        self.model = Model()
        self.source = source
        self.frame_skip = frame_skip

        self.frame_count = 0

        self.fps_counter = 0
        self.fps_start_time = time.time()
        self.current_fps = 0

        self.enable_notifications = enable_notifications

        self.sent_alerts = set()

        if enable_notifications:
            self.notifier = NotificationSystem()
        else:
            self.notifier = None


    def calculate_fps(self):

        self.fps_counter += 1

        if self.fps_counter >= 10:

            elapsed = time.time() - self.fps_start_time

            self.current_fps = self.fps_counter / elapsed

            self.fps_counter = 0

            self.fps_start_time = time.time()

        return self.current_fps


    def process_frame(self, frame):

        resized = cv2.resize(frame, (224, 224))

        rgb_frame = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)

        prediction = self.model.predict(image=rgb_frame)

        label = prediction["label"]

        confidence = prediction["confidence"]

        print("Prediction:", label, "Confidence:", confidence)

        violence_keywords = [
            "fight",
            "attack",
            "weapon",
            "gun",
            "knife",
            "explosion",
            "fire"
        ]

        violence_detected = any(word in label.lower() for word in violence_keywords) and confidence > 0.20

        if violence_detected and self.enable_notifications and self.notifier:

            key = f"{label}_{int(confidence*100)}"

            if key not in self.sent_alerts:

                self.sent_alerts.add(key)

                def send_notification():

                    self.notifier.send_email(label, confidence, frame)

                notification_thread = threading.Thread(
                    target=send_notification,
                    daemon=True
                )

                notification_thread.start()

                print(f"🚨 Email alert sent for {label}")

        return label, confidence, violence_detected


    def is_image_file(self, file_path):

        image_extensions = [".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".gif"]

        _, ext = os.path.splitext(file_path.lower())

        return ext in image_extensions


    def analyze_image(self, image_path):

        print(f"Analyzing image: {image_path}")

        image = cv2.imread(image_path)

        if image is None:

            print("Error reading image")

            return

        label, confidence, violence = self.process_frame(image)

        result_image = self.add_overlay(image, label, confidence, violence)

        cv2.imshow("Image Analysis", result_image)

        print(f"Detection: {label} ({confidence:.2f})")

        cv2.waitKey(0)

        cv2.destroyAllWindows()


    def add_overlay(self, frame, label, confidence, violence_detected):

        height, width = frame.shape[:2]

        overlay = frame.copy()

        cv2.rectangle(overlay, (0, 0), (width, 70), (0, 0, 0), -1)

        frame = cv2.addWeighted(overlay, 0.6, frame, 0.4, 0)

        font = cv2.FONT_HERSHEY_SIMPLEX

        color = (0, 0, 255) if violence_detected else (0, 255, 0)

        cv2.putText(frame, f"{label} ({confidence:.2f})", (20, 30), font, 0.8, color, 2)

        cv2.putText(frame, f"FPS: {self.calculate_fps():.1f}", (width-150, 30), font, 0.8, (255,255,255), 2)

        return frame


    def run_webcam(self):

        print("Starting real-time violence detection")

        print("Press 'q' to quit")

        cap = cv2.VideoCapture(self.source)

        if not cap.isOpened():

            print("Camera error")

            return

        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)

        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        while True:

            ret, frame = cap.read()

            if not ret:

                break

            self.frame_count += 1

            if self.frame_count % self.frame_skip == 0:

                label, confidence, violence = self.process_frame(frame)

                frame = self.add_overlay(frame, label, confidence, violence)

            cv2.imshow("Real-time Violence Detection", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):

                print("Exiting webcam...")

                break

        cap.release()

        cv2.destroyAllWindows()


    def run_video_file(self, video_path):

        print("Analyzing video:", video_path)

        cap = cv2.VideoCapture(video_path)

        if not cap.isOpened():

            print("Video open error")

            return

        while True:

            ret, frame = cap.read()

            if not ret:

                break

            self.frame_count += 1

            if self.frame_count % self.frame_skip == 0:

                label, confidence, violence = self.process_frame(frame)

                frame = self.add_overlay(frame, label, confidence, violence)

            cv2.imshow("Video Analysis", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):

                print("Exiting video analysis...")

                break

        cap.release()

        cv2.destroyAllWindows()

        print("Video analysis complete")


def argument_parser():

    parser = argparse.ArgumentParser(description="Real-time violence detection")

    parser.add_argument("--source", type=str, default="0")

    parser.add_argument("--frame-skip", type=int, default=5)

    parser.add_argument("--no-notifications", action="store_true")

    args = parser.parse_args()

    return args


if __name__ == "__main__":

    args = argument_parser()

    try:

        source = int(args.source)

    except ValueError:

        source = args.source

    enable_notifications = not args.no_notifications

    analyzer = RealTimeVideoAnalyzer(

        source=source,

        frame_skip=args.frame_skip,

        enable_notifications=enable_notifications

    )

    if isinstance(source, int):

        analyzer.run_webcam()

    else:

        if analyzer.is_image_file(source):

            analyzer.analyze_image(source)

        else:

            analyzer.run_video_file(source)