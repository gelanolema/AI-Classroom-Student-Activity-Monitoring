

\# DATASET QUALITY REPORT



\## 1. Project Information

Project Title: Design and Preparation of an Image Corpus for Real-Time Embedded Classroom Student Activity Monitoring Using Computer Vision and Machine Learning.



Model: YOLOv8n

Framework: Ultralytics

Dataset Type: Public classroom activity datasets



\## 2. Dataset Sources



Three public datasets were collected:



1\. Classroom Student Dataset

&#x20;  Source: https://universe.roboflow.com/classroom-na2vo/classroom-student-dataset

&#x20;  License: CC BY 4.0



2\. Classroom Monitoring Dataset

&#x20;  Source: https://universe.roboflow.com/arijit-mukherjee-h4br2/classroom-monitoring-dataset/dataset/2

&#x20;  License: CC BY 4.0



3\. Student Behavior Dataset

&#x20;  Source: https://universe.roboflow.com/bechmarkstudentbehavior/student-behavior-0w3vp

&#x20;  License: CC BY 4.0



Total original images: 2,088



\## 3. Target Activity Classes



The unified dataset contains five target classes:



\- Attending

\- Looking\_Back

\- Side\_Talking

\- Using\_Mobile\_Phone

\- Sleeping



Class mappings were created from the original dataset labels. Some mappings require further manual semantic verification.



\## 4. Dataset Cleaning and Quality Audit



\- Original images collected: 2,088

\- Processed class-folder image entries: 5,229

\- Unique images after deduplication: 1,982

\- Unreadable images in the initial audit: 0

\- Exact duplicate images in the initial 2,058-image train audit: 0

\- Original empty label files: 83

\- Invalid annotation lines detected in unified dataset: 68

\- Invalid zero-width or zero-height annotations removed: 68

\- Valid annotations remaining after repair: 19,307

\- Images in clean dataset: 1,982

\- Missing label files in clean dataset: 0

\- Empty label files in clean dataset: 0

\- Invalid annotation lines in clean dataset: 0



The original datasets were preserved. The 68 invalid bounding-box annotations were removed from the cleaned copy. No images were deleted during this repair.



\## 5. Class Distribution



| Class | Images | Annotations |

|---|---:|---:|

| Attending | 1,924 | 9,501 |

| Looking\_Back | 57 | 75 |

| Side\_Talking | 10 | 32 |

| Using\_Mobile\_Phone | 1,705 | 5,523 |

| Sleeping | 1,533 | 4,176 |



Note: Image counts overlap because one image can contain multiple activity classes.



The dataset is imbalanced. Looking\_Back and Side\_Talking have significantly fewer samples than the other classes.



\## 6. Dataset Splitting



The cleaned dataset was divided into three subsets:



| Split | Images | Percentage |

|---|---:|---:|

| Training | 1,387 | 70% |

| Validation | 396 | 20% |

| Testing | 199 | 10% |

| Total | 1,982 | 100% |



The split was performed at image level using random seed 42.



\## 7. Model Training



Model: YOLOv8n

Epochs: 5

Image size: 416

Batch size: 4

Device: CPU

Training images: 1,387

Validation images: 396



Training completed successfully.



\## 8. Test Evaluation



| Metric | Result |

|---|---:|

| Precision | 71.69% |

| Recall | 46.19% |

| mAP@50 | 51.86% |

| mAP@50-95 | 28.71% |



\### Class-wise mAP@50



| Class | mAP@50 |

|---|---:|

| Attending | 72.1% |

| Looking\_Back | 44.8% |

| Side\_Talking | 0.0% |

| Using\_Mobile\_Phone | 63.9% |

| Sleeping | 78.5% |



Side\_Talking has only two images in the test split. Therefore, its evaluation result is not statistically reliable.



\## 9. Limitations



\- The dataset is imbalanced.

\- Side\_Talking and Looking\_Back have limited samples.

\- Some original class labels require further visual and semantic verification.

\- The random image-level split may allow visually similar images from the same source or scene to appear in different subsets.

\- Five training epochs are only a baseline experiment.

\- CPU-based training and inference have computational limitations.

\- Model predictions require further testing under different classroom conditions.



\## 10. Conclusion



The dataset preparation pipeline successfully combined three public datasets into a unified five-class classroom activity dataset.



The cleaned dataset contains 1,982 images and 19,307 valid annotations. The YOLOv8n baseline model was trained and evaluated successfully.



Further data collection, manual annotation verification, class balancing, and longer model training are recommended to improve reliability and generalization.



