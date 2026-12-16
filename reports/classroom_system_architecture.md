

\# Classroom Student Activity Monitoring System Architecture



\## 1. System Overview



The proposed system uses computer vision and a lightweight YOLOv8n object detection model to identify visible student activities in a classroom. The system is designed with embedded and edge-computing considerations to support efficient local processing.



\## 2. System Architecture Diagram



```text

+----------------------+

|   Classroom Camera   |

+----------------------+

&#x20;          |

&#x20;          v

+----------------------+

|  Image Acquisition   |

|   Capture Frames     |

+----------------------+

&#x20;          |

&#x20;          v

+----------------------+

|    Preprocessing     |

| Resize and Normalize|

+----------------------+

&#x20;          |

&#x20;          v

+----------------------+

|   YOLOv8n Model      |

|  Edge AI Inference   |

+----------------------+

&#x20;          |

&#x20;          v

+----------------------+

| Activity Classification|

| Five Target Classes  |

+----------------------+

&#x20;          |

&#x20;          v

+----------------------+

|   Results Display    |

| Bounding Boxes/Labels|

+----------------------+

&#x20;          |

&#x20;          v

+----------------------+

|    Local Storage     |

| Logs and Reports     |

+----------------------+

```



\## 3. Embedded System Considerations



\- \*\*Processing:\*\* The compact YOLOv8n model is selected as a baseline for possible edge-device deployment.

\- \*\*Memory:\*\* Image resolution, batch size, and model complexity should be controlled to reduce memory consumption.

\- \*\*Real-Time Operation:\*\* Frames should be processed efficiently to minimize delay. Actual real-time performance must be measured on the target embedded hardware.

\- \*\*Privacy:\*\* Only authorized public or consented classroom data should be used. Stored images and results must be protected.

\- \*\*Future Improvement:\*\* Model optimization, quantization, pruning, and hardware acceleration may improve performance.



\## 4. Data Processing Flow



1\. The classroom camera captures an image or video frame.

2\. The image acquisition module receives the frame.

3\. Preprocessing resizes and prepares the image for the model.

4\. YOLOv8n performs object detection and inference.

5\. The system identifies the detected activity classes.

6\. Results are displayed and may be stored locally for reporting.



\## 5. System Limitations



The current implementation is a prototype trained for five epochs using CPU processing. It has not yet been deployed or benchmarked on a dedicated embedded device. Therefore, real-time performance and hardware compatibility require further testing.



