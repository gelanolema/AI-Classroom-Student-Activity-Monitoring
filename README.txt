# CLASSROOM STUDENT ACTIVITY MONITORING

## 1. Project Title
Design and Preparation of an Image Corpus for Real-Time Embedded Classroom Student Activity Monitoring Using Computer Vision and Machine Learning.

## 2. Project Description
This project focuses on preparing a classroom image dataset and developing a computer vision-based student activity monitoring prototype using YOLOv8 and Streamlit.

The system detects five visible classroom activities:
- Attending
- Looking_Back
- Side_Talking
- Using_Mobile_Phone
- Sleeping

## 3. Technologies
- Python
- YOLOv8 (Ultralytics)
- PyTorch
- OpenCV
- Streamlit
- Pandas

## 4. Project Structure
- app/ : Streamlit application
- data/raw/ : Original datasets
- data/processed/ : Prepared and annotated datasets
- models/ : Trained YOLOv8 model
- reports/ : Dataset reports and metadata
- notebooks/ : Notebook workspace
- results/ : Project results
- runs/ : Model training and prediction outputs
- requirements.txt : Python dependencies

## 5. Installation
1. Install Anaconda or Python.
2. Open Anaconda Prompt.
3. Navigate to the project directory.
4. Create and activate a Python environment.
5. Install the required packages:

   pip install -r requirements.txt

## 6. Run the Application
From the project root directory, execute:

   streamlit run app/app.py

Open the local URL displayed in the terminal.

## 7. Model
The application uses the trained model:

models/classroom_activity_yolov8n.pt

## 8. Dataset
The project combines classroom image datasets, cleans annotations, and organizes the final dataset into training, validation, and testing splits.

Final dataset:
- Training: 1,387 images
- Validation: 396 images
- Testing: 199 images
- Total: 1,982 images

## 9. Important Limitations
This is an image-based prototype. It currently processes uploaded images and does not provide continuous live-camera monitoring.

Detection results may contain false positives and missed detections. Bounding-box counts do not necessarily represent unique students.

The model requires further training, evaluation, and optimization before real-world deployment on embedded hardware.

## 10. Dataset Sources and Attribution
The project uses publicly available classroom image datasets from Roboflow Universe. Refer to the original dataset pages and their licenses before redistribution.

## 11. Project Status
Dataset preparation, model training, evaluation, and image-upload-based Streamlit prediction have been completed as a prototype.