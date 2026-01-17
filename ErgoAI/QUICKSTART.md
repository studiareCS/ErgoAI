# ErgoAI Quick Start Guide 🚀

Get up and running with ErgoAI in 5 minutes!

## Step 1: Add Your Pet Doctor Image (Optional but Recommended!)

```bash
# Place your dog doctor image in the assets folder
cp /path/to/your/doctor_dog.png ErgoAI/assets/pet_images/

# Or use any PNG/JPG image
# Transparent PNG works best!
```

**Don't have an image?** No problem! The system will draw a cute cartoon dog for you.

## Step 2: Install Dependencies

```bash
cd ErgoAI

# Activate virtual environment
source ../.venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Step 3: Run ErgoAI!

### Option A: Use the launcher script (easiest)
```bash
./run_ergoai.sh
```

### Option B: Run directly
```bash
source ../.venv/bin/activate
cd src
python main.py
```

## Step 4: Use the Application

1. **Two windows will open:**
   - Main webcam window with pose detection
   - Floating pet assistant (draggable!)

2. **Position yourself:**
   - Sit in front of the camera
   - Make sure your head, shoulders, and torso are visible
   - Distance: 1-2 meters from camera

3. **Watch the feedback:**
   - 🟢 **Green** = Good posture! Keep it up!
   - 🟡 **Yellow** = Needs adjustment
   - 🔴 **Red** = Bad posture, correct now!

4. **Interact with pet:**
   - Drag the pet window anywhere on screen
   - Pet shows different expressions based on your posture
   - Messages change every 5 seconds

5. **Exit:**
   - Press 'q' in webcam window
   - Or click X on pet window

## Troubleshooting

### Camera not working?
```bash
# Check camera index (usually 0, sometimes 1)
# Edit: config/settings.py
CAMERA_INDEX = 0  # Try 1 if 0 doesn't work
```

### Model not found?
```bash
# Make sure yolo26n-pose.pt is in parent directory
ls ../yolo26n-pose.pt

# Or update path in config/settings.py
MODEL_PATH = "/full/path/to/yolo26n-pose.pt"
```

### Pet window not appearing?
```bash
# Check tkinter installation
python -m tkinter

# If error, install tkinter:
# Ubuntu/Debian:
sudo apt-get install python3-tk

# Fedora:
sudo dnf install python3-tkinter
```

### Detection not accurate?
- Improve lighting
- Move closer/farther from camera
- Lower confidence threshold in settings.py:
  ```python
  CONFIDENCE_THRESHOLD = 0.2  # Default is 0.3
  ```

## Customization

### Change Messages
Edit `config/settings.py` and modify `PET_MESSAGES` dictionary.

### Adjust Posture Thresholds
Edit `config/settings.py` and modify `POSTURE_THRESHOLDS` for stricter/looser evaluation.

### Change Pet Position
Edit `config/settings.py`:
```python
PET_POSITION = (100, 100)  # (x, y) screen coordinates
```

## Next Steps

- Read full documentation: `README.md`
- Learn about datasets: `docs/DATASETS.md`
- Customize thresholds: `config/settings.py`
- Add your own pet images: `assets/pet_images/`

## Tips for Best Results

✅ Good lighting (face camera toward light source)
✅ Neutral background
✅ Camera at chest/face height
✅ Wear contrasting colors
✅ Sit still for 1-2 seconds for initial detection

---

**Enjoy healthy computing with ErgoAI! 🏥💻**
