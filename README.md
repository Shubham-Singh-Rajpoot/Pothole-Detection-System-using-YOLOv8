Pothole Detection System using YOLOv8
This is a real-time Pothole Detection System that leverages the YOLOv8 object detection model to identify and highlight potholes in images, live webcam feed, and uploaded video files. The project is built with Python, OpenCV, YOLOv8(ultralytics), NumPy, and Streamlit for an intuitive and interactive interface.

Table of Contents
1. Demo
2. Features
3. Tech Stack
4. Setup Instructions
5. Usage
6. Project Structure
7. Results
8. Future Improvements
9. License

Demo:
You can try the web-based UI for:
* Uploading an image
* Uploading a video
* Live webcam detection

Features:
* Detect potholes using a custom-trained YOLOv8 model.
* Annotate and preview potholes in real-time.
* Live camera feed support with frame-by-frame detection.
* Process and annotate video uploads.
* Download the processed images or videos.
* Adjustable confidence threshold and frame rate.

Tech Stack:
Model: YOLOv8 (YOLOv8m)
Frontend/UI: Streamlit
Backend: Python
Libraries:
* OpenCV
* NumPy
* Pillow (PIL)
* Base64
* Tempfile
* os, shutil

Setup Instructions:
1. Create and Activate Virtual Environment:
    python -m venv venv
    venv\Scripts\activate #On MacOS:source venv/bin/activate

2. Install Required Dependencies:
    pip install -r requirements.txt

3. Download or Train YOLOv8 Model:
    Place the trained weights at: runs/detect/pothole_detector_yolov118/weights/best.pt

4. Run Streamlit App:
    streamlit run streamlit_app.py

Usage:
1. Image Upload
    * Upload a .jpg, .jpeg, or .png file.
    * Potholes are detected and annotated.
    * Option to download the result image.

2. Webcam Detection
    * Start your webcam.
    * Frame-by-frame pothole detection and visualization in real-time.

3. Video Upload
    * Upload a .mp4, .avi, .mov, or .mkv file.
    * Set desired frame rate.
    * Annotated output video is generated for download.

Results
Media Type                      Detection Result
Image	                        Annotated bounding boxes with confidence
Webcam	                        Real-time live detection
Video Upload	                Frame-by-frame detection with playback

Future Improvements:
* Add mobile browser and Android/iOS app support.
* Integration with Google Maps to log GPS location of detected potholes.
* Deployment on cloud via AWS/GCP/Azure or HuggingFace Spaces.
* Optimize with ONNX for lighter edge deployment.
* Add support for multi-class detection like road cracks, manholes, etc.

License:
This project is licensed under the MIT License. Feel free to use and adapt the code as needed.