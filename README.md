\# AI Classroom Student Activity Monitoring



\## Bule Hora University – Software Engineering



\### Project Overview

This project uses computer vision and deep learning to detect and classify student activities in classroom images. It uses the YOLOv8n object detection model to identify different classroom behaviors.



\### Main Objectives

\- Detect student activities from classroom images.

\- Identify different student behaviors using computer vision.

\- Provide visual detection results through a Streamlit application.

\- Support future development for real-time embedded classroom monitoring.



\### Activity Classes

The model detects five activity classes:



1\. Attending

2\. Looking\_Back

3\. Side\_Talking

4\. Using\_Mobile\_Phone

5\. Sleeping



\### Dataset Information

\- Total images: 1,982

\- Training images: 1,387

\- Validation images: 396

\- Testing images: 199



\### Model and Evaluation

\- Model: YOLOv8n

\- Image size: 416 × 416

\- Training epochs: 5

\- Precision: 71.69%

\- Recall: 46.19%

\- mAP@50: 51.86%

\- mAP@50-95: 28.71%



These are baseline experimental results. Performance can be improved with more balanced data and additional training.



\### System Architecture

Camera or image input → Image acquisition → Preprocessing → YOLOv8n inference → Activity classification → Result display.



\*\*Current implementation:\*\* The Streamlit application supports image upload and prediction. Live camera monitoring is a possible future enhancement.



\### Technologies

\- Python

\- YOLOv8 / Ultralytics

\- OpenCV

\- PyTorch

\- Streamlit

\- Pandas



\### Installation



Clone the repository:



```bash

git clone https://github.com/gelanolema/AI-Classroom-Student-Activity-Monitoring.git

cd AI-Classroom-Student-Activity-Monitoring

```



Install dependencies:



```bash

pip install -r requirements.txt

```



\### Run the Application



```bash

streamlit run app/app.py

```



Open the local URL displayed in your terminal.



\### Project Structure



```text

AI-Classroom-Student-Activity-Monitoring/

├── app/

│   └── app.py

├── models/

│   └── classroom\_activity\_yolov8n.pt

├── reports/

├── notebooks/

├── requirements.txt

├── README.md

└── .gitignore

```



\### Limitations and Future Work

\- The current application uses uploaded images rather than continuous live camera input.

\- More training data is needed for underrepresented classes.

\- Future work may include live camera integration, model optimization, and embedded-device deployment.



\### Privacy and Ethical Considerations

Classroom images may contain identifiable students. Data should be collected and used only with appropriate permission and consent. Avoid publishing identifiable student images or personal information.



\### Author

Gelano Lema



Bule Hora University  

Software Engineering

