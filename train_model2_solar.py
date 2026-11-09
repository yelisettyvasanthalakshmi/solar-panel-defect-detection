"""
Training Script for Model 2 (Solar Dataset)
Base Architecture: Enhanced YOLO11-PSA+ (yolo11_pv_psa.yaml)
Pre-trained Backbone: Official COCO yolo11s.pt
Hyperparameters: Strictly matching IEEE Access Base Paper (Section IV-C)
- Epochs: 150
- Batch size: 16
- Image size: 640x640
- Optimizer: SGD (lr0=0.01, momentum=0.937, weight_decay=0.0005)
- Augmentation: close_mosaic=10 (turned off in final 10 epochs)
"""

import os
import sys
import shutil
import time
import torch
from ultralytics import YOLO

if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

def main():
    print("=" * 72)
    print("  TRAINING MODEL 2: SOLAR AERIAL DRONE RGB DEFECTS")
    print("  IEEE Access Base Paper (Feb 2025) Extension")
    print("=" * 72)

    project_root = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_root)

    # 1. Hardware Verification
    if torch.cuda.is_available():
        gpu_name = torch.cuda.get_device_name(0)
        vram = torch.cuda.get_device_properties(0).total_memory / (1024**3)
        print(f"[GPU] Dedicated GPU Detected: {gpu_name} ({vram:.1f} GB VRAM)")
        print(f"[GPU] CUDA Runtime: {torch.version.cuda}")
        device = 0
    else:
        print("[WARNING] CUDA not available, using CPU.")
        device = 'cpu'

    # 2. Paths
    data_yaml = os.path.join(project_root, "solar.v7i.yolov8", "data.yaml")
    model_yaml = os.path.join(project_root, "yolo11_pv_psa.yaml")
    pretrained_weights = os.path.join(project_root, "yolo11s.pt")

    last_checkpoint = os.path.join(project_root, "runs", "detect", "run_model2_solar", "weights", "last.pt")
    start_time = time.time()
    
    if os.path.exists(last_checkpoint):
        print(f"\n[RESUME] Found checkpoint from previous run: {last_checkpoint}")
        print("[RESUME] Resuming Model 2 training seamlessly without losing progress...")
        model = YOLO(last_checkpoint)
        results = model.train(resume=True)
    else:
        print(f"\n[1/4] Loading Enhanced YOLO11-PSA+ Architecture: {model_yaml}")
        model = YOLO(model_yaml)

        print(f"[2/4] Transferring COCO Pre-trained Backbone Weights: {pretrained_weights}")
        model.load(pretrained_weights)

        print(f"\n[3/4] Launching 150-Epoch Training Run on Solar Dataset...")
        print(f"   - Epochs:         {epochs}")
        print(f"   - Batch Size:     {batch_size}")
        print(f"   - Image Size:     {img_size}x{img_size}")
        print(f"   - Optimizer:      SGD (lr0=0.01, momentum=0.937, weight_decay=0.0005)")
        print(f"   - Augmentation:   close_mosaic=10")
        print(f"   - Run Name:       run_model2_solar")
        print("-" * 72)

        try:
            results = model.train(
                data=data_yaml,
                epochs=epochs,
                imgsz=img_size,
                batch=batch_size,
                optimizer='SGD',
                lr0=0.01,
                momentum=0.937,
                weight_decay=0.0005,
                cos_lr=True,
                perspective=0.001,
                close_mosaic=10,
                name='run_model2_solar',
                device=device,
                workers=workers,
                exist_ok=True,
                amp=True,
                plots=True
            )
        except torch.cuda.OutOfMemoryError:
            print("\n[VRAM Fallback] Retrying with batch size 8...")
            torch.cuda.empty_cache()
            results = model.train(
                data=data_yaml,
                epochs=epochs,
                imgsz=img_size,
                batch=8,
                optimizer='SGD',
                lr0=0.01,
                momentum=0.937,
                weight_decay=0.0005,
                cos_lr=True,
                perspective=0.001,
                close_mosaic=10,
                name='run_model2_solar',
                device=device,
                workers=workers,
                exist_ok=True,
                amp=True,
                plots=True
            )

    elapsed_min = (time.time() - start_time) / 60.0
    print(f"\n[4/4] Model 2 Training Complete in {elapsed_min:.1f} minutes!")

    # 4. Evaluation on the 230 Test Images
    print("\n[EVALUATION] Benchmarking Model 2 on Test Split (230 Images)...")
    metrics = model.val(data=data_yaml, split='test')

    map50 = metrics.box.map50 * 100
    prec = metrics.box.p.mean() * 100
    rec = metrics.box.r.mean() * 100

    print("\n" + "=" * 72)
    print("  MODEL 2 BENCHMARK RESULTS vs IEEE ACCESS (2025) TABLE 7")
    print("=" * 72)
    print(f"{'Model':<25} | {'mAP@50 (%)':<12} | {'Precision (%)':<14} | {'Recall (%)':<12}")
    print("-" * 72)
    print(f"{'Base Paper (PSA-det)':<25} | {'72.0':<12} | {'89.0':<14} | {'52.1 (Crisis)':<12}")
    print(f"{'Base Paper (YOLOv8m)':<25} | {'67.2':<12} | {'68.8':<14} | {'66.0':<12}")
    print(f"{'Base Paper (YOLOv8s)':<25} | {'67.1':<12} | {'73.7':<14} | {'61.8':<12}")
    print(f"{'Base Paper (YOLOv6s)':<25} | {'67.0':<12} | {'73.7':<14} | {'61.8':<12}")
    print(f"{'Base Paper (YOLOv9c)':<25} | {'66.7':<12} | {'65.6':<14} | {'47.8':<12}")
    print(f"{'Base Paper (RT-DETR)':<25} | {'61.0':<12} | {'74.8':<14} | {'64.4':<12}")
    print("-" * 72)
    print(f"{'OUR MODEL 2 (YOLO11-PSA+)':<25} | {map50:<12.1f} | {prec:<14.1f} | {rec:<12.1f}")
    print("=" * 72)

    # Save best weights
    best_weights_src = os.path.join(str(metrics.save_dir), "weights", "best.pt")
    if not os.path.exists(best_weights_src):
        import glob
        found = glob.glob("runs/detect/run_model2_solar*/weights/best.pt")
        if found:
            best_weights_src = found[0]

    if os.path.exists(best_weights_src):
        dest = os.path.join(project_root, "best_solar.pt")
        shutil.copyfile(best_weights_src, dest)
        print(f"\n[SAVED] Saved Model 2 best weights to: {dest}")

if __name__ == '__main__':
    main()
