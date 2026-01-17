# Datasets for Ergonomic Posture Detection

This document lists available datasets for training and improving the ErgoAI posture monitoring system.

## Recent Datasets (2024-2025)

### 1. SitPose Dataset (December 2024)
**Description:** Contains six different sitting postures and one standing posture, with 33,409 data points from 36 participants.

**Postures Included:**
- Sitting straight
- Hunching over
- Leaning left
- Leaning right
- Leaning forward
- Reclining
- Standing

**Technology:** Azure Kinect depth sensor
**Link:** [SitPose Paper](https://arxiv.org/html/2412.12216v1)

**Relevance:** Excellent for training sitting posture detection models with depth data.

---

### 2. MultiPosture Dataset (December 2024)
**Description:** Body joints keypoints extracted using MediaPipe for multi-task sitting posture recognition with upper and lower body labels.

**Details:**
- 4,800 frames of 3D skeletal coordinates (x, y, z)
- 11 key body joints tracked
- 13 participants
- Manual labels for upper and lower body postures

**Technology:** MediaPipe Pose Heavy model
**Link:** [MultiPosture on Zenodo](https://zenodo.org/records/14230872)

**Relevance:** Perfect for keypoint-based posture analysis, similar to our YOLO approach.

---

### 3. Multi-View Sitting Posture Dataset (2025)
**Description:** Custom dataset with 99% recognition rate using LGCSPNet model with only 0.097M parameters.

**Link:** [Dataset Repository](https://anonymous.4open.science/r/multi-view-sitting-posture-dataset)

**Relevance:** Lightweight model suitable for real-time applications.

---

### 4. SpineTrack Dataset (2025)
**Description:** First dataset specifically designed for detailed 2D spine pose in unconfined settings.

**Features:**
- Detailed anatomical information on human spine
- Created using active learning pipeline
- Includes SpineTrack-Unreal synthetic dataset
- Focuses on spine alignment and curvature

**Link:** [SpineTrack Paper](https://arxiv.org/pdf/2504.08110)

**Relevance:** Excellent for analyzing spine curvature and slouching detection.

---

### 5. COCO Pose Dataset
**Description:** One of the most widely-used datasets for pose estimation.

**Details:**
- 330,000+ images
- 220,000 labeled images
- 250,000 images with keypoints
- 17 keypoint annotations per person

**Link:** [COCO Dataset](https://cocodataset.org/#keypoints-2024)

**Relevance:** General-purpose pose estimation, base training for YOLO models.

---

### 6. MPII Human Pose Dataset
**Description:** Large-scale dataset for human pose estimation.

**Details:**
- ~25,000 images
- 40,000+ people annotated
- Full body joint annotations

**Link:** [MPII Dataset](http://human-pose.mpi-inf.mpg.de/)

**Relevance:** Good for general pose estimation training.

---

## Research Papers with Custom Datasets

### Forward Head Posture Detection (2024)
Uses graph convolutional networks for 3D pose estimation focusing on forward head posture (FHP).

**Link:** [FHP Study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11384178/)

---

### Smart Chair System Dataset (2025)
**Description:** Pressure sensor-based sitting posture dataset.

**Details:**
- 19 different sitting postures
- 151 frames per posture
- 2,869 total data points
- Uses 32×32 pressure sensor mats

**Link:** [Smart Chair Paper](https://www.mdpi.com/1424-8220/25/18/5610)

**Relevance:** Alternative approach using pressure sensors instead of vision.

---

## Recommendations for ErgoAI

### Best Datasets for Current System:
1. **MultiPosture Dataset** - Most similar to our MediaPipe/YOLO keypoint approach
2. **SpineTrack** - Excellent for spine angle analysis
3. **SitPose** - Comprehensive sitting postures

### For Future Improvements:
- **COCO Pose** - Already using as base, could fine-tune further
- **Custom dataset collection** - Record your own data with labeled good/bad/intermediate postures
- **Synthetic data** - Use SpineTrack-Unreal approach to generate training data

### Data Augmentation Strategies:
1. Use COCO as base pre-trained model
2. Fine-tune on MultiPosture for sitting-specific postures
3. Augment with synthetic data for rare postures
4. Collect real-world data in your target environment

## Sources

- [SitPose Dataset](https://arxiv.org/html/2412.12216v1)
- [MultiPosture Dataset](https://zenodo.org/records/14230872)
- [Multi-View Sitting Posture](https://anonymous.4open.science/r/multi-view-sitting-posture-dataset)
- [SpineTrack Paper](https://arxiv.org/pdf/2504.08110)
- [Forward Head Posture Study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11384178/)
- [Smart Chair System](https://www.mdpi.com/1424-8220/25/18/5610)
- [COCO Dataset](https://cocodataset.org/#keypoints-2024)
- [MPII Dataset](http://human-pose.mpi-inf.mpg.de/)
- [Encord Pose Estimation Datasets](https://encord.com/blog/15-best-free-pose-estimation-datasets/)
