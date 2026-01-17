"""
Pose Detector Module
Handles YOLO model loading and pose detection from webcam
"""

import cv2
from ultralytics import YOLO
from typing import Optional, Tuple
import numpy as np


class PoseDetector:
    """Manages YOLO pose detection from webcam feed"""

    def __init__(self, model_path: str, camera_index: int = 0):
        """
        Initialize pose detector

        Args:
            model_path: Path to YOLO pose model
            camera_index: Webcam index (default 0)
        """
        self.model_path = model_path
        self.camera_index = camera_index
        self.model = None
        self.cap = None

    def load_model(self) -> bool:
        """
        Load YOLO model

        Returns:
            True if successful, False otherwise
        """
        try:
            print(f"Loading YOLO model from {self.model_path}...")
            self.model = YOLO(self.model_path)
            print("Model loaded successfully!")
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False

    def start_camera(self) -> bool:
        """
        Initialize webcam

        Returns:
            True if successful, False otherwise
        """
        try:
            self.cap = cv2.VideoCapture(self.camera_index)
            if not self.cap.isOpened():
                print(f"Error: Could not open camera {self.camera_index}")
                return False
            print(f"Camera {self.camera_index} opened successfully!")
            return True
        except Exception as e:
            print(f"Error starting camera: {e}")
            return False

    def detect_pose(self, conf: float = 0.3, iou: float = 0.5, max_det: int = 10):
        """
        Detect pose from current camera frame

        Args:
            conf: Confidence threshold
            iou: IoU threshold
            max_det: Maximum number of detections

        Returns:
            Tuple of (frame, results) or (None, None) on error
        """
        if self.cap is None or not self.cap.isOpened():
            return None, None

        ret, frame = self.cap.read()
        if not ret:
            return None, None

        # Run pose estimation
        results = self.model(frame, conf=conf, iou=iou, max_det=max_det, verbose=False)

        return frame, results

    def draw_results(self, frame: np.ndarray, results, status: str,
                     status_colors: dict) -> np.ndarray:
        """
        Draw pose estimation results and status on frame

        Args:
            frame: Input frame
            results: YOLO results
            status: Posture status ('good', 'intermediate', 'bad')
            status_colors: Dictionary of status colors

        Returns:
            Annotated frame
        """
        # Draw YOLO keypoints
        annotated_frame = results[0].plot()

        # Add status indicator
        color = status_colors.get(status, (255, 255, 255))

        # Draw status box in top-left corner
        cv2.rectangle(annotated_frame, (10, 10), (250, 80), (0, 0, 0), -1)
        cv2.rectangle(annotated_frame, (10, 10), (250, 80), color, 3)

        # Status text
        status_text = {
            'good': 'POSTURA: BUENA',
            'intermediate': 'POSTURA: REGULAR',
            'bad': 'POSTURA: MALA',
            'no_detection': 'SIN DETECCION'
        }.get(status, 'ANALIZANDO...')

        cv2.putText(annotated_frame, status_text, (20, 45),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        # Draw traffic light indicator
        light_x, light_y = 20, 60
        light_radius = 8

        # Red light
        red_color = (0, 0, 255) if status == 'bad' else (80, 80, 80)
        cv2.circle(annotated_frame, (light_x, light_y), light_radius, red_color, -1)

        # Yellow light
        yellow_color = (0, 255, 255) if status == 'intermediate' else (80, 80, 80)
        cv2.circle(annotated_frame, (light_x + 30, light_y), light_radius, yellow_color, -1)

        # Green light
        green_color = (0, 255, 0) if status == 'good' else (80, 80, 80)
        cv2.circle(annotated_frame, (light_x + 60, light_y), light_radius, green_color, -1)

        return annotated_frame

    def release(self):
        """Release camera resources"""
        if self.cap is not None:
            self.cap.release()
            print("Camera released")

    def __del__(self):
        """Cleanup on destruction"""
        self.release()
