# WORKING MODEL ONLY FOR GETTING RESULTS FOR UPLOADED IMAGES
# import streamlit as st
# import cv2
# import numpy as np
# from ultralytics import YOLO
# from PIL import Image

# # Load trained YOLOv11 model
# model = YOLO("runs/detect/pothole_detector_yolov118/weights/best.pt")

# # Title and description
# st.title("Pothole Detection System using YOLOv11")
# st.markdown("Upload a road image to detect potholes.")

# # File uploader
# uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

# def run_inference(image):
#     results = model(image)[0]  # Perform inference
#     annotated_frame = results.plot()  # Annotated image with bounding boxes
#     return annotated_frame

# # If file is uploaded
# if uploaded_file is not None:
#     # Convert uploaded file to OpenCV format
#     image = Image.open(uploaded_file).convert("RGB")
#     image_np = np.array(image)  # Convert to NumPy array (H, W, 3)

#     # Run inference
#     output_image = run_inference(image_np)

#     # Display the result
#     st.image(output_image, caption="Detected Image", use_column_width=True)



# WORKING APP WITHOUT DOWNLOAD BUTTON, BUT HAVE UPLOAD VIDEO, WEBCAM AND UPLOAD IMAGES BUTTON
# import streamlit as st
# import cv2
# import numpy as np
# from ultralytics import YOLO
# from PIL import Image
# import tempfile
# import os

# # Load YOLOv11 model
# model = YOLO("runs/detect/pothole_detector_yolov118/weights/best.pt")

# # App title
# st.title("Pothole Detection System using YOLOv11")
# st.markdown("Choose an input method to detect potholes using your trained model.")

# # Sidebar for input choice
# option = st.sidebar.radio("Select Input Type", ["Image Upload", "Webcam", "Video Upload"])

# # Inference function
# def detect_and_draw(image):
#     results = model(image)[0]
#     annotated_image = results.plot()
#     return annotated_image

# # 1️⃣ Image Upload
# if option == "Image Upload":
#     uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
#     if uploaded_file:
#         image = Image.open(uploaded_file).convert("RGB")
#         image_np = np.array(image)

#         st.image(image_np, caption="Original Image", use_column_width=True)

#         result_image = detect_and_draw(image_np)

#         st.image(result_image, caption="Detected Potholes", use_column_width=True)

# # 2️⃣ Webcam Live Detection
# elif option == "Webcam":
#     stframe = st.empty()
#     run = st.checkbox("Start Webcam")
#     capture = cv2.VideoCapture(0)

#     while run:
#         ret, frame = capture.read()
#         if not ret:
#             st.warning("Failed to grab frame.")
#             break

#         frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         result_frame = detect_and_draw(frame)
#         stframe.image(result_frame, channels="RGB", use_column_width=True)

#     capture.release()

# # 3️⃣ Video File Upload
# elif option == "Video Upload":
#     uploaded_video = st.file_uploader("Upload a video", type=["mp4", "mov", "avi", "mkv"])
#     if uploaded_video:
#         tfile = tempfile.NamedTemporaryFile(delete=False)
#         tfile.write(uploaded_video.read())

#         cap = cv2.VideoCapture(tfile.name)
#         stframe = st.empty()

#         while cap.isOpened():
#             ret, frame = cap.read()
#             if not ret:
#                 break

#             frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#             result_frame = detect_and_draw(frame)
#             stframe.image(result_frame, channels="RGB", use_column_width=True)

#         cap.release()
#         os.unlink(tfile.name)


import streamlit as st
import cv2
import numpy as np
from ultralytics import YOLO
from PIL import Image
import tempfile
import os
import base64
import shutil

# Load the YOLOv11 model
model = YOLO("runs/detect/pothole_detector_yolov118/weights/best.pt")
st.title("Pothole Detection System using YOLOv8")
st.sidebar.header("Select Input Type")
option = st.sidebar.radio("Choose one:", ["Image Upload", "Webcam", "Video Upload"])

# Inference function (Showing all potholes)
# def detect_and_draw(image):
#     results = model(image)[0]
#     return results.plot()
def detect_and_draw(image):
    results = model(image)[0]
    annotated_image = image.copy()

    for box in results.boxes:
        conf = float(box.conf)
        if conf >= 0.50:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            label = results.names[int(box.cls[0])]
            cv2.rectangle(annotated_image, (x1, y1), (x2, y2), (0, 255, 0), 2)
            text = f'{label}: {conf:.2f}'
            cv2.putText(annotated_image, text, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

    return annotated_image


# Helper for download link
def get_download_link(file_path, label):
    with open(file_path, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode()
    href = f'<a href="data:file/mp4;base64,{b64}" download="{os.path.basename(file_path)}">{label}</a>'
    return href

# Image Upload
if option == "Image Upload":
    uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")
        image_np = np.array(image)
        st.image(image_np, caption="Original Image", use_column_width=True)

        result_image = detect_and_draw(image_np)
        st.image(result_image, caption="Detected Potholes", use_column_width=True)

        # Save result image
        result_path = "output_detected_image.jpg"
        Image.fromarray(result_image).save(result_path)
        with open(result_path, "rb") as file:
            st.download_button("Download Result Image", file, file_name="pothole_detected.jpg", mime="image/jpeg")

# Webcam Live Detection
elif option == "Webcam":
    run = st.checkbox("Start Webcam")
    stframe = st.empty()
    capture = cv2.VideoCapture(0)

    while run:
        ret, frame = capture.read()
        if not ret:
            st.warning("Webcam not accessible.")
            break
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = detect_and_draw(frame)
        stframe.image(result, channels="RGB", use_column_width=True)

    capture.release()

# Video Upload + Annotate + Download
elif option == "Video Upload":
    uploaded_video = st.file_uploader("Upload a video", type=["mp4", "avi", "mov", "mkv"])
    frame_rate = st.slider("Select Frame Rate for Output Video (FPS)", 1, 60, 24)

    if uploaded_video:
        tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
        tfile.write(uploaded_video.read())
        tfile.close()

        cap = cv2.VideoCapture(tfile.name)
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        width, height = int(cap.get(3)), int(cap.get(4))

        output_path = "annotated_output.mp4"
        out = cv2.VideoWriter(output_path, fourcc, frame_rate, (width, height))

        stframe = st.empty()
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        progress_bar = st.progress(0)

        current_frame = 0
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            annotated = detect_and_draw(rgb_frame)
            bgr_annotated = cv2.cvtColor(annotated, cv2.COLOR_RGB2BGR)
            out.write(bgr_annotated)
            stframe.image(annotated, channels="RGB", use_column_width=True)
            current_frame += 1
            progress_bar.progress(min(current_frame / frame_count, 1.0))

        cap.release()
        out.release()
        st.success("✅ Video Processing Complete!")

        with open(output_path, "rb") as f:
            st.download_button("Download Annotated Video", f, file_name="pothole_detected_video.mp4", mime="video/mp4")
