# Fire-and-Smoke-Detection
Real Time Fire and Smoke Detection System used to classify and generate IoT alerts to the specified users

## **📌 Project Overview**

The Fire and Smoke Detection System with Severity Estimation and IoT-Based Alerts is an intelligent real-time surveillance solution designed to detect fire and smoke incidents using deep learning and computer vision techniques.
The system uses the YOLO-based object detection model to identify fire and smoke from CCTV footage, live camera feeds, or uploaded images. Beyond basic detection, it estimates the severity of an incident by considering factors such as detection confidence and the area occupied by the detected fire or smoke.
Based on the estimated severity level, the system can trigger automated alerts through an IoT-based notification mechanism, helping users respond quickly to potential fire hazards and minimize damage.

## **🎯 Key Features**

1. Real-Time Fire Detection: Identifies fire in live video streams and surveillance footage.
2. Smoke Detection: Detects smoke at an early stage to support timely fire prevention.
3. Severity Estimation: Classifies detected incidents into Low, Medium, and High severity levels.
4. YOLO-Based Object Detection: Uses deep learning for accurate and efficient fire and smoke localization.
5. IoT-Based Alerts: Sends automated notifications when fire or smoke is detected.
6. Bounding Box Visualization: Highlights detected fire and smoke regions with confidence scores.
7. Incident Monitoring: Provides detection details to support faster decision-making.


## **Dataset**
**Dataset1 :**
- This is a collection of 11027 labeled images to detect fire/smoke occurrences in realistic scenarios. The images have been annotated with bounding boxes and classes written in YOLO format, with classes fire and smoke. 
- The split-up is 80% Training with 10,090 fire images and 9724 smoke images, 10% Validation with 1,255 fire images and 1,241 smoke images, 10% Testing with 1,255 fire images and 1,241 smoke images. 
- This dataset can be used to test/train fire/smoke detectors with models such as YOLOv8, YOLOv9, etc. Dedicated models can be developed using this database.
- [Dataset Link] (https://drive.google.com/file/d/1GxRvg-yZIrDd-CCG9O0rMLyR6fIjZAZE/view?usp=drive_link)

**Dataset2 :**
- This dataset consists of 5,000 pictures of indoor scenes, which contain labeled objects for the purpose of fire and smoke detection. 
- The pictures contain bounding box annotation for the visible fire and smoke in indoor scenes including homes, offices, and buildings.
- [Dataset Link] ("https://drive.google.com/file/d/1s1jW7ubuHui5eplrjdQke30fZXoVV9XW/view?usp=drive_link")

## **Colab Work**
Google Colab is used in the project development. Used for training and testing the model and also for enchancing the model performance.
Colab Link: https://colab.research.google.com/drive/1EmiBQTi_LbNYOuLkUeQJx411hEm_Od0x?usp=sharing
  
## **Based on the calculated score, incidents are categorized into:**

* Low: Minor detected fire or smoke activity.
* Medium: Moderate fire or smoke activity requiring attention.
* High: Significant detected activity requiring immediate attention.

## 🛠️ **Technologies Used**

* Programming Language: Python
* Deep Learning: YOLO (Object Detection)
* Computer Vision: OpenCV
* Model Training: PyTorch
* Development Environment: Google Colab / VS Code
* IoT Integration: IoT-based notification and alert mechanism
* Alert System: Automated incident notifications

## 🔄 **System Workflow**

1. Capture input through a CCTV camera, webcam, or video stream.
2. Process the incoming frames using OpenCV.
3. Pass the processed frames to the trained YOLO detection model.
4. Identify fire and smoke along with their confidence scores.
5. Calculate the severity score using detection confidence and bounding-box area.
6. Classify the incident as Low, Medium, or High severity.
7. Trigger IoT-based alerts based on the detected incident and its severity.

## **🔮 Future Enhancements**

* Integration with multiple CCTV cameras for large-scale monitoring.
* GPS-based incident location tracking.
* SMS, email, and mobile application notifications.
* Improved detection performance under varying lighting and environmental conditions.
* Historical incident logging and severity analytics dashboard.
* Integration with automated fire suppression systems.
