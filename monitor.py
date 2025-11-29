#!/usr/bin/env python3
"""
Construction Site Monitoring Tool
Detects objects in construction site video footage using YOLOv8.
"""

import cv2
from ultralytics import YOLO
import argparse
import os

def process_video(source_path, output_path):
    """
    Process a video file to detect construction objects.
    """
    if not os.path.exists(source_path):
        print(f"Error: Source file not found at {source_path}")
        return

    print("Loading YOLOv8 model...")
    model = YOLO('yolov8n.pt') 

    # Open the video file
    cap = cv2.VideoCapture(source_path)
    
    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    # Get video properties
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    
    # Define the codec and create VideoWriter object
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    print(f"Processing video: {source_path}")
    print(f"Output will be saved to: {output_path}")

    frame_count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Run YOLOv8 inference on the frame
        results = model(frame, verbose=False)

        # Visualize the results on the frame
        annotated_frame = results[0].plot()

        # Write the annotated frame
        out.write(annotated_frame)

        frame_count += 1
        if frame_count % 30 == 0:
            print(f"Processed {frame_count} frames...")

    # Release everything if job is finished
    cap.release()
    out.release()
    print("Video processing complete.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Construction Site Monitoring")
    parser.add_argument("--source", type=str, required=True, help="Path to input video file")
    parser.add_argument("--output", type=str, default="output.mp4", help="Path to output video file")
    
    args = parser.parse_args()
    
    process_video(args.source, args.output)
