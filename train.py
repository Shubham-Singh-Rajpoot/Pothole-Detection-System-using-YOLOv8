from ultralytics import YOLO

model = YOLO('yolov8m.pt')
if __name__ == "__main__":
    model.train(
        data='config.yaml',
        epochs=100,
        imgsz=640,
        batch=16,
        name='pothole_detector_yolov11',
        device=0)
