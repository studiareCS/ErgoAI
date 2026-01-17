"""
ErgoAI - Main Application
Real-time posture monitoring and ergonomic risk prevention system
"""

import cv2
import sys
import os
import tkinter as tk

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.pose_detector import PoseDetector
from src.posture_analyzer import PostureAnalyzer
from src.pet_assistant import PetAssistant
from config.settings import *


def main():
    """Main application entry point"""

    print("=" * 60)
    print("ErgoAI - Ergonomic Posture Monitoring System")
    print("=" * 60)
    print()

    # Initialize pose detector
    print("[1/3] Initializing pose detector...")
    detector = PoseDetector(MODEL_PATH, CAMERA_INDEX)

    if not detector.load_model():
        print("ERROR: Failed to load YOLO model")
        return

    if not detector.start_camera():
        print("ERROR: Failed to start camera")
        return

    # Initialize posture analyzer
    print("[2/3] Initializing posture analyzer...")
    analyzer = PostureAnalyzer(POSTURE_THRESHOLDS)

    # Initialize pet assistant
    print("[3/3] Initializing pet assistant...")
    pet_images_path = os.path.join(os.path.dirname(os.path.dirname(__file__)),
                                    'assets', 'pet_images')

    # Convert BGR colors to RGB for tkinter
    rgb_colors = {k: (v[2], v[1], v[0]) for k, v in STATUS_COLORS.items()}

    try:
        pet = PetAssistant(pet_images_path, PET_MESSAGES, rgb_colors, PET_POSITION)
    except Exception as e:
        print(f"Warning: Could not initialize pet assistant: {e}")
        pet = None

    print()
    print("=" * 60)
    print("System ready!")
    print("Press 'q' in the webcam window to quit")
    print("You can drag the pet assistant window with your mouse")
    print("=" * 60)
    print()

    # Create webcam window
    cv2.namedWindow("ErgoAI - Posture Monitor")

    try:
        while True:
            # Detect pose
            frame, results = detector.detect_pose(
                conf=CONFIDENCE_THRESHOLD,
                iou=IOU_THRESHOLD,
                max_det=MAX_DETECTIONS
            )

            if frame is None:
                print("Error reading frame")
                break

            # Analyze posture
            analysis = analyzer.analyze_posture(results)
            status = analysis['overall_status']

            # Update pet assistant
            if pet is not None:
                pet.update_status(status)
                try:
                    pet.update()
                except tk.TclError:
                    # Window was closed
                    pass

            # Draw results on frame
            annotated_frame = detector.draw_results(frame, results, status, STATUS_COLORS)

            # Add metrics overlay
            if analysis['detected']:
                y_offset = 100
                for metric_name, metric_data in analysis['metrics'].items():
                    if metric_data['value'] is not None:
                        text = f"{metric_name}: {metric_data['value']:.1f} ({metric_data['status']})"
                        color = STATUS_COLORS.get(metric_data['status'], (255, 255, 255))
                        cv2.putText(annotated_frame, text, (10, y_offset),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
                        y_offset += 25

            # Display frame
            cv2.imshow("ErgoAI - Posture Monitor", annotated_frame)

            # Check for quit
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Cleanup
        print("\nCleaning up...")
        detector.release()
        cv2.destroyAllWindows()
        if pet is not None:
            try:
                pet.close()
            except:
                pass

        print("Goodbye!")


if __name__ == "__main__":
    main()
