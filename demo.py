#!/usr/bin/env python3
"""
Demo script for Real-time Violence Detection System
Shows all available features and usage examples
"""

import os
import sys
import time
import argparse
from model import Model


def demo_image_analysis():
    """Demonstrate image analysis capabilities"""
    print("=" * 60)
    print("IMAGE ANALYSIS DEMO")
    print("=" * 60)
    
    model = Model()
    
    # Test with sample images
    data_dir = "./data"
    if os.path.exists(data_dir):
        image_files = [f for f in os.listdir(data_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        if image_files:
            print(f"Found {len(image_files)} sample images")
            
            import cv2
            for i, image_file in enumerate(image_files[:3]):  # Test first 3 images
                image_path = os.path.join(data_dir, image_file)
                print(f"\n[{i+1}] Analyzing: {image_file}")
                
                # Read and analyze image
                image = cv2.imread(image_path)
                if image is not None:
                    # Convert BGR to RGB for model
                    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                    prediction = model.predict(image=rgb_image)
                    
                    print(f"   Detection: {prediction['label'].title()}")
                    print(f"   Confidence: {prediction['confidence']:.3f}")
                else:
                    print(f"   Error: Could not read image")
        else:
            print("No sample images found in ./data directory")
    else:
        print("Data directory not found")


def demo_webcam_info():
    """Show webcam analysis information"""
    print("\n" + "=" * 60)
    print("WEBCAM REAL-TIME ANALYSIS")
    print("=" * 60)
    
    print("To start real-time webcam analysis, run:")
    print("  python realtime_analysis.py --source 0")
    print("\nOptions:")
    print("  --frame-skip N    Process every Nth frame (default: 5)")
    print("  --source N        Camera index (0, 1, 2, ...)")
    print("\nControls:")
    print("  Press 'q' to quit")
    print("  Press 's' to save current frame")
    print("\nPerformance tips:")
    print("  - Increase --frame-skip for better performance")
    print("  - Decrease --frame-skip for better accuracy")


def demo_video_analysis():
    """Show video analysis information"""
    print("\n" + "=" * 60)
    print("VIDEO FILE ANALYSIS")
    print("=" * 60)
    
    print("To analyze a video file, run:")
    print("  python realtime_analysis.py --source path/to/video.mp4")
    print("\nSupported formats: MP4, AVI, MOV, MKV, WMV, FLV")
    print("\nThe script will:")
    print("  1. Process every Nth frame (configurable)")
    print("  2. Add detection overlays")
    print("  3. Save output video with results")
    print("  4. Show processing progress")


def demo_streamlit_app():
    """Show Streamlit app information"""
    print("\n" + "=" * 60)
    print("STREAMLIT WEB APPLICATION")
    print("=" * 60)
    
    print("To start the web interface, run:")
    print("  streamlit run app.py")
    print("\nFeatures:")
    print("  1. Image Analysis Tab")
    print("     - Upload and analyze images")
    print("     - Get instant predictions")
    print("\n  2. Video Upload Tab")
    print("     - Upload video files")
    print("     - Real-time processing with progress bar")
    print("     - Detection summary and timeline")
    print("\n  3. Real-time Webcam Tab")
    print("     - Instructions for webcam analysis")
    print("     - Command examples and options")


def demo_video_utilities():
    """Show video processing utilities"""
    print("\n" + "=" * 60)
    print("VIDEO PROCESSING UTILITIES")
    print("=" * 60)
    
    print("Additional video processing tools available in video_utils.py:")
    print("\nFeatures:")
    print("  - Extract frames from videos")
    print("  - Create videos from frame sequences")
    print("  - Resize and trim videos")
    print("  - Add timestamps and overlays")
    print("  - Get detailed video information")
    print("\nExample usage:")
    print("  from video_utils import VideoProcessor")
    print("  processor = VideoProcessor()")
    print("  info = processor.get_video_info('video.mp4')")


def main():
    parser = argparse.ArgumentParser(description="Violence Detection System Demo")
    parser.add_argument('--demo', type=str, choices=['image', 'webcam', 'video', 'streamlit', 'utils', 'all'],
                       default='all', help='Choose which demo to run')
    
    args = parser.parse_args()
    
    print("🔍 REAL-TIME VIOLENCE DETECTION SYSTEM")
    print("Detect violence, fights, fire, car crashes and more!")
    
    if args.demo == 'all' or args.demo == 'image':
        demo_image_analysis()
    
    if args.demo == 'all' or args.demo == 'webcam':
        demo_webcam_info()
    
    if args.demo == 'all' or args.demo == 'video':
        demo_video_analysis()
    
    if args.demo == 'all' or args.demo == 'streamlit':
        demo_streamlit_app()
    
    if args.demo == 'all' or args.demo == 'utils':
        demo_video_utilities()
    
    print("\n" + "=" * 60)
    print("QUICK START COMMANDS")
    print("=" * 60)
    print("1. Web Interface:     streamlit run app.py")
    print("2. Webcam Analysis:   python realtime_analysis.py")
    print("3. Video Analysis:    python realtime_analysis.py --source video.mp4")
    print("4. Image Analysis:    python realtime_analysis.py --source image.jpg")
    print("5. This Demo:         python demo.py")
    print("\nFor more options, use --help with any script")


if __name__ == "__main__":
    main()
