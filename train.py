from ultralytics import YOLO

model = YOLO("models/baseline/best.pt")

print("Baseline classes:")
for idx, name in model.names.items():
    print(f"  {idx}: {name}")

model.train(
    data="data.yaml",
    epochs=100,
    imgsz=640,
    batch=16,
    freeze=5,        # freeze early backbone layers to protect original 9 classes
    project="runs/hazard_detect",
    name="10class_finetune_shovel_fresh",
    patience=40,
    save=True,
    plots=True,
    val=True,
)
