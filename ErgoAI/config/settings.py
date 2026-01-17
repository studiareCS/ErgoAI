"""
ErgoAI Configuration Settings
"""

# YOLO Model Configuration
MODEL_PATH = "../yolo26n-pose.pt"
CONFIDENCE_THRESHOLD = 0.3
IOU_THRESHOLD = 0.5
MAX_DETECTIONS = 10

# Camera Configuration
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Posture Thresholds (in degrees) - Optimized for SAGITTAL (side) view
# Based on Craniovertebral Angle (CVA) ergonomic research
# Scale: 180° = perfect alignment, lower = worse posture
POSTURE_THRESHOLDS = {
    # Neck angle (forward head posture - CVA based)
    # Measures deviation of ear from vertical line above shoulder
    'neck_angle': {
        'good': (165, 180),          # Within 15° of vertical - excellent
        'intermediate': (145, 165),  # 15-35° forward lean - needs attention
        'bad': (0, 145)              # >35° forward - significant FHP
    },
    # Torso angle (slouching/leaning)
    # Measures shoulder position relative to hip vertical
    'torso_angle': {
        'good': (165, 180),          # Nearly upright
        'intermediate': (145, 165),  # Moderate forward lean
        'bad': (0, 145)              # Severe slouch
    },
    # Shoulder symmetry (difference between shoulder heights)
    # Note: Less reliable in sagittal view, consider disabling
    'shoulder_symmetry': {
        'good': (0, 10),             # Balanced shoulders
        'intermediate': (10, 25),    # Slight asymmetry
        'bad': (25, 180)             # Significant asymmetry
    }
}

# Posture Status Colors (BGR for OpenCV)
STATUS_COLORS = {
    'good': (0, 255, 0),        # Green
    'intermediate': (0, 255, 255),  # Yellow
    'bad': (0, 0, 255)          # Red
}

# Pet Assistant Configuration
PET_WINDOW_SIZE = (300, 400)
PET_POSITION = (50, 50)  # Initial position on screen
PET_TRANSPARENCY = 0.95  # 0.0 = fully transparent, 1.0 = opaque

# Pet Messages
PET_MESSAGES = {
    'good': [
        "Excelente postura!",
        "Muy bien! Sigue asi!",
        "Postura perfecta!",
        "Tu espalda te lo agradece!"
    ],
    'intermediate': [
        "Ajusta un poco tu postura",
        "Intenta sentarte mas recto",
        "Cuidado con la postura",
        "Mejora tu posicion un poco"
    ],
    'bad': [
        "ALERTA: Mala postura!",
        "Corrige tu postura ahora!",
        "Tu espalda esta sufriendo!",
        "Sientate derecho, por favor!"
    ],
    'no_detection': [
        "Donde estas?",
        "Buscando...",
        "No te veo!",
        "Posicionate frente a la camara"
    ]
}

# Update Intervals
FPS = 30
POSTURE_UPDATE_INTERVAL = 0.5  # seconds
MESSAGE_CHANGE_INTERVAL = 5.0  # seconds
