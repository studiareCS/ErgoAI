# ErgoAI 🏥

**A deep learning and computer vision-based system for real-time posture monitoring and ergonomic risk prevention**

ErgoAI uses YOLO pose estimation to analyze your sitting posture in real-time and provides immediate feedback through a friendly pet assistant, similar to classic Windows XP assistants like Clippy!

## Features

- 🎯 **Real-time Posture Detection**: Monitors your posture using webcam and YOLO pose estimation
- 🚦 **3-Level Assessment**: Classifies posture as Good (Green), Intermediate (Yellow), or Bad (Red)
- 🐕 **Pet Doctor Assistant**: Adorable floating pet assistant that provides feedback
- 📊 **Ergonomic Metrics**: Analyzes neck angle, torso alignment, and shoulder symmetry
- 🪟 **Windows XP Style**: Draggable, transparent assistant window (no borders!)
- 💡 **Educational**: Learn about proper ergonomic posture while working

## System Architecture

```
ErgoAI/
├── src/
│   ├── main.py                 # Main application entry point
│   ├── pose_detector.py        # YOLO pose detection module
│   ├── posture_analyzer.py     # Ergonomic posture analysis
│   └── pet_assistant.py        # Floating pet assistant GUI
├── config/
│   └── settings.py             # Configuration and thresholds
├── assets/
│   └── pet_images/             # Pet doctor images (PNG/JPG)
├── docs/
│   └── DATASETS.md             # Available datasets for training
└── requirements.txt            # Python dependencies
```

## Installation

### 1. Prerequisites
- Python 3.8+
- Webcam
- Virtual environment (recommended)

### 2. Setup

```bash
# Navigate to project directory
cd ErgoAI

# Create virtual environment (if not exists)
python -m venv ../.venv

# Activate virtual environment
source ../.venv/bin/activate  # On Linux/Mac
# or
..\.venv\Scripts\activate  # On Windows

# Install dependencies
pip install -r requirements.txt
```

### 3. Add Pet Images (Optional but Recommended!)

Place your pet doctor images (PNG or JPG) in:
```
ErgoAI/assets/pet_images/
```

The system will automatically load the first image found. If no image is provided, a cute cartoon dog will be drawn instead.

### 4. Download YOLO Model

Make sure the YOLO pose model is in the parent directory:
```
Proyecto/
├── yolo26n-pose.pt  # YOLO model
└── ErgoAI/          # This project
```

Or update the `MODEL_PATH` in `config/settings.py` to point to your model location.

## Usage

### Run the Application

```bash
cd src
python main.py
```

### Controls

- **Drag Pet**: Click and drag the pet assistant window anywhere on screen
- **Close Pet**: Click the red X button on the pet window
- **Quit**: Press 'q' in the webcam window

### Understanding the Feedback

#### Traffic Light System 🚦

- 🟢 **Green (Good)**: Excellent posture! Keep it up!
- 🟡 **Yellow (Intermediate)**: Minor issues, adjust your posture
- 🔴 **Red (Bad)**: Poor posture detected, correct immediately!

#### Metrics Analyzed

1. **Neck Angle**: Detects forward head posture
   - Good: 150-180° (upright)
   - Intermediate: 120-150° (slight forward lean)
   - Bad: <120° (significant forward head)

2. **Torso Angle**: Detects slouching
   - Good: 160-180° (upright)
   - Intermediate: 135-160° (moderate slouch)
   - Bad: <135° (severe slouch)

3. **Shoulder Symmetry**: Detects uneven shoulders
   - Good: 0-10° (balanced)
   - Intermediate: 10-25° (slight asymmetry)
   - Bad: >25° (significant asymmetry)

## Configuration

Edit `config/settings.py` to customize:

- **Thresholds**: Adjust posture angle thresholds
- **Messages**: Customize pet assistant messages
- **Camera**: Change camera index or resolution
- **Model**: Update model path and detection parameters

## Ergonomic Guidelines

### Proper Sitting Posture:

1. ✅ **Head**: Aligned with shoulders, not jutting forward
2. ✅ **Shoulders**: Relaxed and level, not hunched
3. ✅ **Back**: Straight with natural curves maintained
4. ✅ **Arms**: At 90° angle when typing
5. ✅ **Feet**: Flat on floor or footrest
6. ✅ **Screen**: At eye level, arm's length away

### Tips:

- 💺 Take breaks every 30 minutes
- 🚶 Stand and stretch regularly
- 💪 Strengthen core and back muscles
- 👀 Follow the 20-20-20 rule (every 20 min, look 20 feet away for 20 sec)

## Available Datasets

See [docs/DATASETS.md](docs/DATASETS.md) for comprehensive list of datasets you can use to improve the system, including:

- **MultiPosture Dataset** (4,800 frames, 13 participants)
- **SitPose Dataset** (33,409 data points, 6 postures)
- **SpineTrack Dataset** (detailed spine pose annotations)
- **COCO Pose** (330K+ images with keypoints)

## Technical Details

### Pose Estimation
- **Model**: YOLOv8/YOLOv26 Pose
- **Keypoints**: 17 COCO body keypoints
- **Inference**: Real-time (~30 FPS on modern hardware)

### Posture Analysis
- **Method**: Geometric angle calculations from keypoints
- **Based on**: Ergonomic research and OSHA guidelines
- **Features**: Neck angle, torso angle, shoulder symmetry

### Pet Assistant
- **Framework**: Tkinter with PIL/Pillow
- **Style**: Transparent, borderless window
- **Features**: Draggable, animated, context-aware messages

## Troubleshooting

### Camera not detected
```bash
# Check available cameras
ls /dev/video*  # Linux
# Update CAMERA_INDEX in settings.py
```

### Model not found
```bash
# Update MODEL_PATH in config/settings.py
MODEL_PATH = "/full/path/to/yolo26n-pose.pt"
```

### Pet assistant not showing
- Check tkinter installation: `python -m tkinter`
- Verify PIL/Pillow is installed: `pip install pillow`

### Poor detection accuracy
- Improve lighting conditions
- Position camera at chest height
- Sit within 1-2 meters of camera
- Lower CONFIDENCE_THRESHOLD in settings.py

## Future Improvements

- [ ] Multi-person tracking
- [ ] Historical posture statistics and reports
- [ ] Sound alerts for prolonged bad posture
- [ ] Integration with standing desk controllers
- [ ] Mobile app companion
- [ ] Fine-tuning on ergonomic-specific datasets
- [ ] Support for side-view posture analysis
- [ ] Customizable pet appearances and animations

## Contributing

Contributions are welcome! Areas for improvement:

1. **Dataset Collection**: Help create labeled ergonomic posture dataset
2. **Model Fine-tuning**: Train on ergonomic-specific data
3. **UI/UX**: Improve pet assistant animations and messages
4. **Testing**: Test on different environments and cameras
5. **Documentation**: Add more examples and guides

## License

This project is for educational and research purposes.

## Acknowledgments

- **Ultralytics YOLOv8**: Pose estimation model
- **COCO Dataset**: Pre-trained pose keypoints
- **Research Papers**: Ergonomic posture studies (see DATASETS.md)
- **Inspiration**: Windows XP assistants (Clippy, Dog, Wizard)

## References

- [Ultralytics YOLO](https://docs.ultralytics.com)
- [OSHA Computer Workstation Ergonomics](https://www.osha.gov/etools/computer-workstations/positions)
- [Ergonomic Posture Research](docs/DATASETS.md)

---

**Stay healthy, work smart! 🏥💻**

*Your posture today determines your health tomorrow.*
