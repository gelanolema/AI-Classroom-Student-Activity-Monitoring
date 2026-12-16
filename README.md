# 🎓 AI Classroom Student Activity Monitoring

### An AI-Powered Classroom Behavior Detection System Using YOLOv8

<p align="center">

**Bule Hora University | Software Engineering**

*Artificial Intelligence • Computer Vision • Deep Learning • Embedded Systems*

</p>

---

## 📌 Project Overview

AI Classroom Student Activity Monitoring is a computer vision and deep learning project designed to detect and classify student activities in classroom images.

The system uses the **YOLOv8n object detection model** to identify different student behaviors and presents the detection results through a user-friendly Streamlit web application.

The project aims to support intelligent classroom monitoring and provide a foundation for future real-time embedded classroom monitoring systems.

---

## 🎯 Project Objectives

- Develop an AI-based system for classroom student activity detection.
- Detect and classify different student behaviors using computer vision.
- Apply YOLOv8n for object detection and activity recognition.
- Build an interactive application using Streamlit.
- Prepare a foundation for future real-time embedded deployment.
- Evaluate model performance using standard object detection metrics.

---

## 🚀 Key Features

| Feature | Description |
|---|---|
| AI Object Detection | Uses YOLOv8n for student activity detection. |
| Five Activity Classes | Identifies five classroom behavior categories. |
| Image Upload | Allows users to upload classroom images. |
| Visual Predictions | Displays detected activities and bounding boxes. |
| Model Evaluation | Reports precision, recall and mAP metrics. |
| Streamlit Interface | Provides a simple interactive web application. |

---

## 🧠 Activity Detection Classes

The trained model identifies five classroom activity categories:

| Class ID | Activity Class | Description |
|---|---|---|
| 0 | Attending | Student appears to be attending to the lesson. |
| 1 | Looking_Back | Student is looking backward. |
| 2 | Side_Talking | Student appears to be talking sideways. |
| 3 | Using_Mobile_Phone | Student is using a mobile phone. |
| 4 | Sleeping | Student appears to be sleeping. |

---

## 📊 Dataset Information

The prepared dataset contains **1,982 images** divided into three subsets.

| Dataset Split | Number of Images |
|---|---:|
| Training | 1,387 |
| Validation | 396 |
| Testing | 199 |
| **Total** | **1,982** |

### Dataset Class Distribution

| Activity Class | Images |
|---|---:|
| Attending | 1,924 |
| Looking_Back | 57 |
| Side_Talking | 10 |
| Using_Mobile_Phone | 1,705 |
| Sleeping | 1,533 |

**Dataset Note:** The dataset is not included in this public GitHub repository because of its large size and classroom image privacy considerations. Dataset metadata and quality reports are available in the `reports/` directory.

---

## ⚙️ Model Architecture

The project uses **YOLOv8n (You Only Look Once – Nano)**, a lightweight object detection model selected for its potential suitability for resource-constrained and embedded applications.

### System Workflow

```text
        CLASSROOM IMAGE
               |
               v
       IMAGE ACQUISITION
               |
               v
        PREPROCESSING
               |
               v
       YOLOv8n MODEL
          INFERENCE
               |
               v
     ACTIVITY CLASSIFICATION
               |
               v
       DETECTION RESULTS
               |
               v
       STREAMLIT DISPLAY
```

### Model Configuration

| Parameter | Value |
|---|---|
| Model | YOLOv8n |
| Input Image Size | 416 × 416 |
| Training Epochs | 5 |
| Training Device | CPU |
| Number of Classes | 5 |

---

## 📈 Model Evaluation Results

The trained model was evaluated using the testing dataset.

| Evaluation Metric | Result |
|---|---:|
| Precision | 71.69% |
| Recall | 46.19% |
| mAP@50 | 51.86% |
| mAP@50-95 | 28.71% |

### Understanding the Results

- **Precision:** Measures the proportion of predicted detections that are correct.
- **Recall:** Measures the proportion of actual objects successfully detected.
- **mAP@50:** Measures mean average precision at an IoU threshold of 0.50.
- **mAP@50-95:** Measures average precision across multiple IoU thresholds.

**Evaluation Note:** These results represent an initial baseline experiment trained for five epochs on a CPU. Performance can potentially improve through additional training, improved class balance, and dataset expansion.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| YOLOv8 / Ultralytics | Object detection |
| PyTorch | Deep learning framework |
| OpenCV | Image processing |
| Streamlit | Web application interface |
| Pandas | Dataset and metadata management |
| NumPy | Numerical operations |

---

## 💻 Installation and Setup

Follow these steps to run the project on your computer.

### Step 1: Clone the Repository

```bash
git clone https://github.com/gelanolema/AI-Classroom-Student-Activity-Monitoring.git
```

### Step 2: Navigate to the Project Directory

```bash
cd AI-Classroom-Student-Activity-Monitoring
```

### Step 3: Create a Python Environment (Optional)

```bash
conda create -n classroom_ai python=3.11
conda activate classroom_ai
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app/app.py
```

### Step 6: Open the Application

After running the command, Streamlit displays a local URL in the terminal, usually:

```text
http://localhost:8501
```

Open this URL in your web browser.

---

## 📂 Project Structure

```text
AI-Classroom-Student-Activity-Monitoring/
│
├── app/
│   └── app.py
│
├── models/
│   └── classroom_activity_yolov8n.pt
│
├── reports/
│   ├── classroom_system_architecture.md
│   ├── dataset_quality_report.md
│   ├── final_dataset_metadata.csv
│   └── other evaluation reports
│
├── audit_all_images.py
├── audit_clean_dataset.py
├── audit_image_label_pairs.py
├── audit_processed_dataset.py
├── audit_unified_dataset.py
│
├── create_complete_project_package.py
├── create_discuss_review.py
├── create_final_metadata.py
├── create_final_package.py
├── create_unified_dataset.py
│
├── diagnose_invalid_labels.py
├── evaluate_test.py
├── inspect_discuss.py
├── predict_sample.py
├── prepare_remaining_classes.py
├── prepare_side_talking.py
├── repair_unified_labels.py
├── split_dataset.py
├── train_model.py
│
├── Classroom_Student_Activity_Monitoring_Report.docx
├── requirements.txt
├── README.md
├── README.txt
├── yolov8n.pt
└── .gitignore
```

---

## ⚠️ Current Limitations

- The current application performs detection on uploaded images.
- Continuous live-camera monitoring has not yet been implemented.
- The dataset has class imbalance, especially in Looking_Back and Side_Talking.
- The initial model was trained for only five epochs.
- CPU-based training and inference may limit processing speed.

---

## 🔮 Future Improvements

The following improvements are proposed for future development:

1. Integrate live classroom camera monitoring.
2. Expand the dataset and improve class balance.
3. Train the model for additional epochs.
4. Improve detection accuracy and recall.
5. Optimize the model for embedded devices.
6. Explore model quantization and hardware acceleration.
7. Develop a more comprehensive classroom monitoring dashboard.

---

## 🔐 Privacy and Ethical Considerations

Classroom monitoring involves images that may contain identifiable students.

Therefore:

- Obtain appropriate permission and consent before collecting classroom images.
- Protect student identity and personal information.
- Do not publicly share identifiable student images without authorization.
- Use collected data responsibly for educational and research purposes.

---

## 👨‍💻 Author

**Gelano Lema**

Software Engineering  
**Bule Hora University**

### Academic Project

AI-Based Classroom Student Activity Monitoring Using YOLOv8

---

## 🔗 Project Repository

**GitHub:**  
https://github.com/gelanolema/AI-Classroom-Student-Activity-Monitoring

---

<p align="center">

**Developed for Academic and Research Purposes**

*Bule Hora University – Software Engineering*

</p>
