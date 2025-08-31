from ultralytics import YOLO

model = YOLO('runs/detect/pothole_detector_yolov11/weights/best.pt')
model.export(format='onnx')