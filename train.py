from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO("yolov8n-cls.pt")
    model.train(
        data="dataset",
        epochs=40,
        imgsz=224,
        patience=10,       # stop early if it stops improving
        degrees=15,        # random rotation
        scale=0.5,         # random zoom
        hsv_v=0.5,         # random brightness
        name="v3",         # saves to runs\classify\v2
    )