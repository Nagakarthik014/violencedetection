import cv2
import numpy as np
import os
from datetime import datetime


class VideoProcessor:
    """Utility class for video processing operations"""
    
    def __init__(self):
        self.supported_formats = ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv']
    
    def get_video_info(self, video_path):
        """Get detailed information about a video file"""
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            return None
        
        info = {
            'fps': cap.get(cv2.CAP_PROP_FPS),
            'frame_count': int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
            'width': int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
            'height': int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
            'duration': cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS),
            'codec': cap.get(cv2.CAP_PROP_FOURCC)
        }
        
        cap.release()
        return info
    
    def extract_frames(self, video_path, output_dir, frame_interval=30):
        """Extract frames from video at specified intervals"""
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            raise ValueError(f"Could not open video: {video_path}")
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        frame_count = 0
        extracted_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            if frame_count % frame_interval == 0:
                filename = f"frame_{frame_count:06d}.jpg"
                output_path = os.path.join(output_dir, filename)
                cv2.imwrite(output_path, frame)
                extracted_count += 1
            
            frame_count += 1
        
        cap.release()
        return extracted_count
    
    def create_video_from_frames(self, frames_dir, output_path, fps=30):
        """Create a video from a directory of frames"""
        # Get all frame files
        frame_files = sorted([f for f in os.listdir(frames_dir) if f.endswith('.jpg')])
        
        if not frame_files:
            raise ValueError("No frame files found in directory")
        
        # Read first frame to get dimensions
        first_frame = cv2.imread(os.path.join(frames_dir, frame_files[0]))
        height, width = first_frame.shape[:2]
        
        # Create video writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        # Write frames
        for frame_file in frame_files:
            frame_path = os.path.join(frames_dir, frame_file)
            frame = cv2.imread(frame_path)
            out.write(frame)
        
        out.release()
        return len(frame_files)
    
    def trim_video(self, input_path, output_path, start_time, end_time):
        """Trim video between start_time and end_time (in seconds)"""
        cap = cv2.VideoCapture(input_path)
        
        if not cap.isOpened():
            raise ValueError(f"Could not open video: {input_path}")
        
        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        start_frame = int(start_time * fps)
        end_frame = int(end_time * fps)
        
        # Create video writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        # Seek to start frame
        cap.set(cv2.CAP_PROP_POS_FRAMES, start_frame)
        
        frame_count = start_frame
        while frame_count < end_frame:
            ret, frame = cap.read()
            if not ret:
                break
            
            out.write(frame)
            frame_count += 1
        
        cap.release()
        out.release()
        return frame_count - start_frame
    
    def resize_video(self, input_path, output_path, scale_factor=0.5):
        """Resize video by scale factor"""
        cap = cv2.VideoCapture(input_path)
        
        if not cap.isOpened():
            raise ValueError(f"Could not open video: {input_path}")
        
        fps = cap.get(cv2.CAP_PROP_FPS)
        original_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        original_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        new_width = int(original_width * scale_factor)
        new_height = int(original_height * scale_factor)
        
        # Create video writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (new_width, new_height))
        
        frame_count = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Resize frame
            resized_frame = cv2.resize(frame, (new_width, new_height))
            out.write(resized_frame)
            frame_count += 1
        
        cap.release()
        out.release()
        return frame_count
    
    def add_timestamp(self, frame, timestamp=None):
        """Add timestamp overlay to frame"""
        if timestamp is None:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Create overlay
        overlay = frame.copy()
        h, w = frame.shape[:2]
        
        # Add semi-transparent background for text
        cv2.rectangle(overlay, (10, h-40), (300, h-10), (0, 0, 0), -1)
        alpha = 0.7
        frame = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
        
        # Add timestamp text
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(frame, timestamp, (15, h-20), font, 0.6, (255, 255, 255), 1)
        
        return frame
    
    def create_detection_overlay(self, frame, label, confidence, bbox=None):
        """Create detection overlay with label and confidence"""
        h, w = frame.shape[:2]
        
        # Create overlay for text background
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, 80), (0, 0, 0), -1)
        alpha = 0.7
        frame = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
        
        # Add detection text
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.8
        thickness = 2
        
        # Label
        label_text = f"Detection: {label.title()}"
        cv2.putText(frame, label_text, (10, 30), font, font_scale, (0, 255, 0), thickness)
        
        # Confidence
        conf_text = f"Confidence: {confidence:.2f}"
        cv2.putText(frame, conf_text, (10, 60), font, font_scale, (0, 255, 255), thickness)
        
        # Add bounding box if provided
        if bbox is not None:
            x, y, w_box, h_box = bbox
            cv2.rectangle(frame, (x, y), (x + w_box, y + h_box), (0, 255, 0), 2)
        
        return frame
    
    def is_video_file(self, file_path):
        """Check if file is a supported video format"""
        _, ext = os.path.splitext(file_path.lower())
        return ext in self.supported_formats
    
    def get_frame_at_time(self, video_path, timestamp):
        """Get frame at specific timestamp (in seconds)"""
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            raise ValueError(f"Could not open video: {video_path}")
        
        fps = cap.get(cv2.CAP_PROP_FPS)
        frame_number = int(timestamp * fps)
        
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = cap.read()
        
        cap.release()
        
        if ret:
            return frame
        else:
            raise ValueError(f"Could not read frame at timestamp {timestamp}")


# Example usage functions
def demo_video_processing():
    """Demonstrate video processing capabilities"""
    processor = VideoProcessor()
    
    # Example video path
    video_path = "sample_video.mp4"
    
    if processor.is_video_file(video_path):
        # Get video info
        info = processor.get_video_info(video_path)
        print(f"Video Info: {info}")
        
        # Extract frames
        frames_dir = "extracted_frames"
        extracted_count = processor.extract_frames(video_path, frames_dir, frame_interval=30)
        print(f"Extracted {extracted_count} frames to {frames_dir}")
        
        # Resize video
        resized_path = "resized_video.mp4"
        frame_count = processor.resize_video(video_path, resized_path, scale_factor=0.5)
        print(f"Resized video with {frame_count} frames saved to {resized_path}")


if __name__ == "__main__":
    demo_video_processing()
