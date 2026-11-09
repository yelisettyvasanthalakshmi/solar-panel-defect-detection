"""
Dataset Arranger for Solar PV Defect Detection
Matches the Exact Ratios and Splits from IEEE Access (Feb 2025) Base Paper:
1. Panel-2 Dataset:
   - Ratio: 8:1:1 (80% Train, 10% Val, 10% Test)
   - Val: 240 images, Test: 240 images, Train: 1,900 images
   - Classes (3): ['scratches', 'broken grids', 'defaced']
2. Solar Dataset:
   - Ratio: 86.46% Train, 8.58% Val, 4.96% Test
   - Train: 4,009 images, Val: 398 images, Test: 230 images
   - Classes (4): ['bird_drop', 'clean', 'cracked', 'dust']
"""

import os
import shutil
import random
from collections import Counter

def arrange_panel_2(base_dir="panel-2", seed=42):
    random.seed(seed)
    print("=" * 70)
    print("  ARRANGING PANEL-2 DATASET (8:1:1 RATIO)")
    print("=" * 70)

    train_img_dir = os.path.join(base_dir, "train", "images")
    train_lbl_dir = os.path.join(base_dir, "train", "labels")
    valid_img_dir = os.path.join(base_dir, "valid", "images")
    valid_lbl_dir = os.path.join(base_dir, "valid", "labels")
    test_img_dir = os.path.join(base_dir, "test", "images")
    test_lbl_dir = os.path.join(base_dir, "test", "labels")

    os.makedirs(test_img_dir, exist_ok=True)
    os.makedirs(test_lbl_dir, exist_ok=True)

    # 1. Clean dangling unpaired files in train
    train_imgs = {os.path.splitext(f)[0]: f for f in os.listdir(train_img_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))}
    train_lbls = {os.path.splitext(f)[0]: f for f in os.listdir(train_lbl_dir) if f.lower().endswith('.txt')}
    
    unpaired_imgs = set(train_imgs.keys()) - set(train_lbls.keys())
    unpaired_lbls = set(train_lbls.keys()) - set(train_imgs.keys())
    
    if unpaired_imgs or unpaired_lbls:
        unpaired_dir = os.path.join(base_dir, "_unpaired_backup")
        os.makedirs(unpaired_dir, exist_ok=True)
        for k in unpaired_imgs:
            shutil.move(os.path.join(train_img_dir, train_imgs[k]), os.path.join(unpaired_dir, train_imgs[k]))
        for k in unpaired_lbls:
            shutil.move(os.path.join(train_lbl_dir, train_lbls[k]), os.path.join(unpaired_dir, train_lbls[k]))
        print(f"  Cleaned {len(unpaired_imgs)} unpaired images and {len(unpaired_lbls)} unpaired labels from train.")

    # 2. Check valid pairs (currently 480)
    valid_imgs = [f for f in os.listdir(valid_img_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    valid_pairs = []
    for f in valid_imgs:
        stem = os.path.splitext(f)[0]
        lbl_file = stem + ".txt"
        if os.path.exists(os.path.join(valid_lbl_dir, lbl_file)):
            valid_pairs.append((f, lbl_file))

    print(f"  Total matched pairs in valid folder: {len(valid_pairs)}")
    
    # Check if test already has files
    existing_test = [f for f in os.listdir(test_img_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    if len(existing_test) == 0 and len(valid_pairs) == 480:
        # Split exactly into 240 valid and 240 test (base paper exact numbers)
        random.shuffle(valid_pairs)
        test_pairs = valid_pairs[240:]
        print(f"  Moving {len(test_pairs)} pairs to test set (to get exact 240 val / 240 test)...")
        for img_name, lbl_name in test_pairs:
            shutil.move(os.path.join(valid_img_dir, img_name), os.path.join(test_img_dir, img_name))
            shutil.move(os.path.join(valid_lbl_dir, lbl_name), os.path.join(test_lbl_dir, lbl_name))

    # Recount
    n_train = len([f for f in os.listdir(train_img_dir) if f.lower().endswith(('.jpg', '.png'))])
    n_val = len([f for f in os.listdir(valid_img_dir) if f.lower().endswith(('.jpg', '.png'))])
    n_test = len([f for f in os.listdir(test_img_dir) if f.lower().endswith(('.jpg', '.png'))])
    total = n_train + n_val + n_test

    print(f"\n  Final Panel-2 Counts:")
    print(f"    Train: {n_train} images ({n_train/total*100:.2f}%) [Base Paper: 1,920 / 80.0%]")
    print(f"    Val:   {n_val} images ({n_val/total*100:.2f}%) [Base Paper:   240 / 10.0%]")
    print(f"    Test:  {n_test} images ({n_test/total*100:.2f}%) [Base Paper:   240 / 10.0%]")
    print(f"    Total: {total} images")

    # Update data.yaml
    yaml_path = os.path.join(base_dir, "data.yaml")
    abs_base = os.path.abspath(base_dir).replace("\\", "/")
    yaml_content = f"""path: {abs_base}
train: train/images
val: valid/images
test: test/images

nc: 3
names: ['scratches', 'broken grids', 'defaced']
"""
    with open(yaml_path, "w") as f:
        f.write(yaml_content)
    print(f"  [OK] Updated {yaml_path}")


def arrange_solar(base_dir="solar.v7i.yolov8"):
    print("\n" + "=" * 70)
    print("  VERIFYING SOLAR DATASET (86.46% / 8.58% / 4.96% RATIO)")
    print("=" * 70)

    train_img_dir = os.path.join(base_dir, "train", "images")
    valid_img_dir = os.path.join(base_dir, "valid", "images")
    test_img_dir = os.path.join(base_dir, "test", "images")

    n_train = len([f for f in os.listdir(train_img_dir) if f.lower().endswith(('.jpg', '.png', '.jpeg'))])
    n_val = len([f for f in os.listdir(valid_img_dir) if f.lower().endswith(('.jpg', '.png', '.jpeg'))])
    n_test = len([f for f in os.listdir(test_img_dir) if f.lower().endswith(('.jpg', '.png', '.jpeg'))])
    total = n_train + n_val + n_test

    print(f"  Final Solar Counts:")
    print(f"    Train: {n_train} images ({n_train/total*100:.2f}%) [Base Paper: 4,706 / 86.46%]")
    print(f"    Val:   {n_val} images ({n_val/total*100:.2f}%) [Base Paper:   467 /  8.58%]")
    print(f"    Test:  {n_test} images ({n_test/total*100:.2f}%) [Base Paper:   270 /  4.96%]")
    print(f"    Total: {total} images")

    # Update data.yaml
    yaml_path = os.path.join(base_dir, "data.yaml")
    abs_base = os.path.abspath(base_dir).replace("\\", "/")
    yaml_content = f"""path: {abs_base}
train: train/images
val: valid/images
test: test/images

nc: 4
names: ['bird_drop', 'clean', 'cracked', 'dust']
"""
    with open(yaml_path, "w") as f:
        f.write(yaml_content)
    print(f"  [OK] Updated {yaml_path}")

if __name__ == "__main__":
    arrange_panel_2("panel-2")
    arrange_solar("solar.v7i.yolov8")
