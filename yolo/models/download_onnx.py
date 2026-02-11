from ultralytics import YOLO

# model = YOLO("yolov3u.pt")
model = YOLO("yolov3-tinyu.pt")

model.export(format='onnx', imgsz=416, opset=12)