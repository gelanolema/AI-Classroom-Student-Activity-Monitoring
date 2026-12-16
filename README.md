# 🎓 AI Classroom Student Activity Monitoring

### An AI-Powered Classroom Behavior Detection System Using YOLOv8

<p align="center">

**Bule Hora University | Software Engineering**

*Artificial Intelligence • Computer Vision • Deep Learning • Embedded Systems*

</p>

---

## 📌 1. Project Overview

AI Classroom Student Activity Monitoring is an artificial intelligence and computer vision project designed to detect and classify student activities in classroom images.

The system uses the **YOLOv8n object detection model** to identify different classroom behaviors and presents the detection results through an interactive Streamlit web application.

The project aims to support intelligent classroom activity analysis and establish a foundation for future real-time, embedded classroom monitoring systems.

## 🎯 2. Project Objectives

- Develop an AI-based system for classroom student activity detection.
- Detect and classify different student behaviors using computer vision.
- Apply YOLOv8n for object detection.
- Develop an interactive application using Streamlit.
- Evaluate model performance using standard object detection metrics.
- Establish a foundation for future real-time embedded deployment.

## 🚀 3. Key Features

| Feature | Description |
|---|---|
| AI Object Detection | Uses YOLOv8n to detect student activities. |
| Five Activity Classes | Recognizes five classroom behavior categories. |
| Image Upload | Allows users to upload classroom images. |
| Visual Predictions | Displays detected activities with bounding boxes. |
| Model Evaluation | Reports precision, recall, and mAP metrics. |
| Streamlit Interface | Provides an interactive web application. |

## 🧠 4. Activity Detection Classes

The trained model recognizes five classroom activity categories:

| Class ID | Activity Class | Description |
|---|---|---|
| 0 | Attending | Student appears to be paying attention to the lesson. |
| 1 | Looking_Back | Student appears to be looking backward. |
| 2 | Side_Talking | Student appears to be talking to another student. |
| 3 | Using_Mobile_Phone | Student appears to be using a mobile phone. |
| 4 | Sleeping | Student appears to be sleeping. |

## 📊 5. Dataset Information

The prepared dataset contains **1,982 unique images**, divided into three subsets.

### Dataset Split

| Dataset Split | Number of Images |
|---|---:|
| Training | 1,387 |
| Validation | 396 |
| Testing | 199 |
| **Total** | **1,982** |

### Class Distribution

| Activity Class | Images Containing Class |
|---|---:|
| Attending | 1,924 |
| Looking_Back | 57 |
| Side_Talking | 10 |
| Using_Mobile_Phone | 1,705 |
| Sleeping | 1,533 |

**Dataset Note:** These class counts may overlap because a single image can contain multiple activity classes. Therefore, the class counts should not be added together to calculate the total number of unique images.

The dataset is not included in this public GitHub repository because of its large size and classroom image privacy considerations. Dataset metadata and quality reports are available in the `reports/` directory.

## ⚙️ 6. Model Architecture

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

## 📈 7. Model Evaluation Results

The trained model was evaluated using the prepared testing dataset.

| Evaluation Metric | Result |
|---|---:|
| Precision | 71.69% |
| Recall | 46.19% |
| mAP@50 | 51.86% |
| mAP@50–95 | 28.71% |

### Understanding the Evaluation Metrics

- **Precision:** Measures how many predicted detections are correct.
- **Recall:** Measures how many actual objects are successfully detected.
- **mAP@50:** Measures mean Average Precision at an IoU threshold of 0.50.
- **mAP@50–95:** Measures average precision across IoU thresholds from 0.50 to 0.95.

**Evaluation Note:** These results represent an initial baseline experiment trained for five epochs using a CPU. Model performance may improve through additional training, dataset expansion, class balancing, and model optimization.

## 🛠️ 8. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| YOLOv8 / Ultralytics | Object detection |
| PyTorch | Deep learning framework |
| OpenCV | Image processing |
| Streamlit | Web application interface |
| Pandas | Dataset and metadata management |
| NumPy | Numerical operations |

## 💻 9. Installation and Setup

Follow these steps to run the project on your computer.

### Step 1: Clone the Repository

```bash
git clone https://github.com/gelanolema/AI-Classroom-Student-Activity-Monitoring.git
```

### Step 2: Navigate to the Project Directory

```bash
cd AI-Classroom-Student-Activity-Monitoring
```

### Step 3: Create and Activate a Python Environment

This step is optional but recommended.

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

After running the command, Streamlit displays a local URL in the terminal. The default address is usually:

```text
http://localhost:8501
```

Open this address in your web browser to access the application.

**Important:** The trained model file must be available in the expected `models/` directory for the application to perform predictions.

## 📂 10. Project Structure

The main project files are organized as follows:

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
│   └── evaluation and dataset reports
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

**Note:** The original dataset, training outputs, and large ZIP archives are excluded from the public repository.

## ⚠️ 11. Current Limitations

- The current application performs detection on uploaded images.
- Continuous live-camera monitoring has not yet been implemented.
- The dataset has class imbalance, especially in `Looking_Back` and `Side_Talking`.
- The initial model was trained for only five epochs.
- CPU-based training and inference may limit processing speed.
- Detection performance requires further improvement before practical deployment.

## 🔮 12. Future Improvements

The following improvements are proposed for future development:

1. Integrate live classroom camera monitoring.
2. Expand the dataset and improve class balance.
3. Train the model for additional epochs.
4. Improve detection accuracy and recall.
5. Optimize the model for embedded devices.
6. Explore model quantization and hardware acceleration.
7. Develop a more comprehensive classroom monitoring dashboard.
8. Evaluate real-time performance on suitable hardware.

## 🔐 13. Privacy and Ethical Considerations

Classroom monitoring involves images that may contain identifiable students. Responsible data handling is essential.

- Obtain appropriate permission and consent before collecting classroom images.
- Protect student identity and personal information.
- Do not publicly share identifiable student images without authorization.
- Store collected data securely.
- Use the collected data responsibly for educational and research purposes.

## 👨‍💻 14. Author

**Gelano Lema**

Software Engineering  
**Bule Hora University**

### Academic Project

**AI-Based Classroom Student Activity Monitoring Using YOLOv8**

## 🔗 15. Project Repository

**GitHub Repository:**

https://github.com/gelanolema/AI-Classroom-Student-Activity-Monitoring

---

<p align="center">

**Developed for Academic and Research Purposes**

*Bule Hora University – Software Engineering*

</p>