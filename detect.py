from ultralytics import YOLO

model = YOLO('runs/detect/pothole_detector_yolov11/weights/best.pt')
results = model('test_image.jpg', save=True)