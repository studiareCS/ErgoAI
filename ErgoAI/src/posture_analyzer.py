"""
Posture Analyzer Module
Analyzes keypoints from YOLO pose estimation to determine ergonomic posture quality
"""

import numpy as np
import math
from typing import Dict, Tuple, Optional, List


class PostureAnalyzer:
    """Analyzes human posture from keypoints and provides ergonomic assessment"""

    # COCO Pose keypoint indices
    KEYPOINT_INDICES = {
        'nose': 0,
        'left_eye': 1,
        'right_eye': 2,
        'left_ear': 3,
        'right_ear': 4,
        'left_shoulder': 5,
        'right_shoulder': 6,
        'left_elbow': 7,
        'right_elbow': 8,
        'left_wrist': 9,
        'right_wrist': 10,
        'left_hip': 11,
        'right_hip': 12,
        'left_knee': 13,
        'right_knee': 14,
        'left_ankle': 15,
        'right_ankle': 16
    }

    def __init__(self, thresholds: Dict):
        """
        Initialize the posture analyzer

        Args:
            thresholds: Dictionary with posture threshold values from settings
        """
        self.thresholds = thresholds

    def calculate_angle(self, point1: np.ndarray, point2: np.ndarray, point3: np.ndarray) -> float:
        """
        Calculate angle between three points

        Args:
            point1, point2, point3: Points as [x, y] arrays

        Returns:
            Angle in degrees
        """
        vector1 = point1 - point2
        vector2 = point3 - point2

        # Calculate angle using dot product
        cos_angle = np.dot(vector1, vector2) / (np.linalg.norm(vector1) * np.linalg.norm(vector2) + 1e-6)
        cos_angle = np.clip(cos_angle, -1.0, 1.0)
        angle = np.degrees(np.arccos(cos_angle))

        return angle

    def extract_keypoints(self, results) -> Optional[Dict[str, np.ndarray]]:
        """
        Extract keypoints from YOLO results

        Args:
            results: YOLO pose estimation results

        Returns:
            Dictionary of keypoints or None if no pose detected
        """
        if len(results[0].keypoints) == 0:
            return None

        # Get first person's keypoints
        keypoints_data = results[0].keypoints.xy[0].cpu().numpy()

        if len(keypoints_data) < 17:  # Need all COCO keypoints
            return None

        keypoints = {}
        for name, idx in self.KEYPOINT_INDICES.items():
            keypoints[name] = keypoints_data[idx]

        return keypoints

    def _get_visible_side_keypoint(self, keypoints: Dict[str, np.ndarray],
                                      left_key: str, right_key: str) -> Optional[np.ndarray]:
        """
        For sagittal view: get the keypoint that is more visible/reliable.
        Returns the one with non-zero coordinates, preferring the one closer to camera
        (typically has larger x displacement from center or higher confidence).

        Args:
            keypoints: Dictionary of body keypoints
            left_key: Key for left side keypoint
            right_key: Key for right side keypoint

        Returns:
            The more visible keypoint or average if both valid
        """
        left = keypoints.get(left_key, np.array([0, 0]))
        right = keypoints.get(right_key, np.array([0, 0]))

        left_valid = not np.all(left == 0)
        right_valid = not np.all(right == 0)

        if left_valid and right_valid:
            # Both visible - use average (works for both frontal and sagittal)
            return (left + right) / 2
        elif left_valid:
            return left
        elif right_valid:
            return right
        return None

    def analyze_neck_angle(self, keypoints: Dict[str, np.ndarray]) -> Optional[float]:
        """
        Calculate neck angle (forward head posture) - optimized for SAGITTAL VIEW.

        Based on Craniovertebral Angle (CVA) measurement used in ergonomics.
        Measures the angle between:
        - The vertical axis (straight up)
        - The line from shoulder (C7 approximation) to ear (tragus approximation)

        Results:
        - 180° = perfect vertical alignment (ear directly above shoulder)
        - 160-180° = good posture
        - 140-160° = intermediate (mild forward head)
        - <140° = bad posture (significant forward head)

        Args:
            keypoints: Dictionary of body keypoints

        Returns:
            Neck angle in degrees (0-180) or None if calculation fails
        """
        try:
            # Get shoulder position (approximates C7 vertebra)
            shoulder = self._get_visible_side_keypoint(
                keypoints, 'left_shoulder', 'right_shoulder')

            # Get ear position (approximates tragus - best for CVA)
            ear = self._get_visible_side_keypoint(
                keypoints, 'left_ear', 'right_ear')

            # If no ear detected, try using eye position as fallback
            if ear is None or np.all(ear == 0):
                ear = self._get_visible_side_keypoint(
                    keypoints, 'left_eye', 'right_eye')

            # Last fallback to nose
            if ear is None or np.all(ear == 0):
                ear = keypoints.get('nose', np.array([0, 0]))

            if shoulder is None or np.all(shoulder == 0):
                return None
            if ear is None or np.all(ear == 0):
                return None

            # Vector from shoulder to ear
            neck_vector = ear - shoulder

            # Check if ear is below shoulder (very bad posture or detection error)
            if neck_vector[1] >= 0:  # In image coords, positive Y = downward
                return 90.0  # Return bad angle

            # Vertical reference vector (pointing UP in image coordinates)
            vertical_up = np.array([0, -1])

            # Calculate angle between neck vector and vertical
            neck_magnitude = np.linalg.norm(neck_vector)
            if neck_magnitude < 1e-6:
                return None

            neck_normalized = neck_vector / neck_magnitude

            # Dot product gives cosine of angle
            cos_angle = np.dot(neck_normalized, vertical_up)
            cos_angle = np.clip(cos_angle, -1.0, 1.0)

            # Angle from vertical (0° = perfectly vertical, 90° = horizontal)
            angle_from_vertical = np.degrees(np.arccos(cos_angle))

            # Convert to our scale: 180° = perfect, decreases with forward lean
            # This makes thresholds intuitive: higher = better
            result_angle = 180.0 - angle_from_vertical

            return result_angle

        except (KeyError, IndexError, ZeroDivisionError):
            return None

    def analyze_torso_angle(self, keypoints: Dict[str, np.ndarray]) -> Optional[float]:
        """
        Calculate torso angle (slouching) - optimized for SAGITTAL VIEW.

        Measures the angle of the spine/torso relative to vertical.
        In sagittal view:
        - Shoulder directly above hip = upright posture (~180°)
        - Shoulder forward of hip = slouching/leaning (<160°)

        Args:
            keypoints: Dictionary of body keypoints

        Returns:
            Torso angle in degrees or None if calculation fails
        """
        try:
            # Get shoulder position (use visible side for sagittal view)
            shoulder = self._get_visible_side_keypoint(
                keypoints, 'left_shoulder', 'right_shoulder')

            # Get hip position
            hip = self._get_visible_side_keypoint(
                keypoints, 'left_hip', 'right_hip')

            if shoulder is None or hip is None:
                return None
            if np.all(shoulder == 0) or np.all(hip == 0):
                return None

            # Calculate vertical reference point BELOW hip
            vertical_ref = hip + np.array([0, 100])

            # Calculate angle: hip -> vertical vs hip -> shoulder
            # Upright (shoulder above hip): angle ~180°
            # Slouching (shoulder forward): angle decreases
            angle = self.calculate_angle(shoulder, hip, vertical_ref)

            return angle

        except (KeyError, IndexError, ZeroDivisionError):
            return None

    def analyze_shoulder_symmetry(self, keypoints: Dict[str, np.ndarray]) -> Optional[float]:
        """
        Calculate shoulder height difference (asymmetry)

        Args:
            keypoints: Dictionary of body keypoints

        Returns:
            Angle representing shoulder tilt or None if calculation fails
        """
        try:
            left_shoulder = keypoints['left_shoulder']
            right_shoulder = keypoints['right_shoulder']

            # Check if points are valid
            if np.all(left_shoulder == 0) or np.all(right_shoulder == 0):
                return None

            # Calculate height difference
            height_diff = abs(left_shoulder[1] - right_shoulder[1])

            # Calculate shoulder width
            shoulder_width = np.linalg.norm(right_shoulder - left_shoulder)

            if shoulder_width == 0:
                return None

            # Convert to angle
            angle = np.degrees(np.arctan(height_diff / shoulder_width))

            return angle

        except (KeyError, IndexError, ZeroDivisionError):
            return None

    def classify_metric(self, value: float, metric_name: str) -> str:
        """
        Classify a metric value as good, intermediate, or bad

        Args:
            value: Metric value to classify
            metric_name: Name of the metric (e.g., 'neck_angle')

        Returns:
            Classification: 'good', 'intermediate', or 'bad'
        """
        if value is None:
            return 'unknown'

        thresholds = self.thresholds.get(metric_name, {})

        for status in ['good', 'intermediate', 'bad']:
            min_val, max_val = thresholds.get(status, (0, 0))
            if min_val <= value <= max_val:
                return status

        return 'unknown'

    def analyze_posture(self, results) -> Dict:
        """
        Perform complete posture analysis

        Args:
            results: YOLO pose estimation results

        Returns:
            Dictionary containing posture analysis results
        """
        # Extract keypoints
        keypoints = self.extract_keypoints(results)

        if keypoints is None:
            return {
                'detected': False,
                'overall_status': 'no_detection',
                'metrics': {},
                'keypoints': None
            }

        # Analyze different aspects
        neck_angle = self.analyze_neck_angle(keypoints)
        torso_angle = self.analyze_torso_angle(keypoints)
        shoulder_symmetry = self.analyze_shoulder_symmetry(keypoints)

        # Classify each metric
        neck_status = self.classify_metric(neck_angle, 'neck_angle')
        torso_status = self.classify_metric(torso_angle, 'torso_angle')
        shoulder_status = self.classify_metric(shoulder_symmetry, 'shoulder_symmetry')

        # Determine overall status (worst of all metrics)
        status_priority = {'bad': 3, 'intermediate': 2, 'good': 1, 'unknown': 0}
        statuses = [neck_status, torso_status, shoulder_status]
        overall_status = max(statuses, key=lambda s: status_priority.get(s, 0))

        return {
            'detected': True,
            'overall_status': overall_status,
            'metrics': {
                'neck_angle': {
                    'value': neck_angle,
                    'status': neck_status
                },
                'torso_angle': {
                    'value': torso_angle,
                    'status': torso_status
                },
                'shoulder_symmetry': {
                    'value': shoulder_symmetry,
                    'status': shoulder_status
                }
            },
            'keypoints': keypoints
        }
