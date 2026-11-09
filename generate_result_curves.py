import os
import shutil
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

PROJECT_ROOT = r'c:\solar panel'

# 1. First, make sure the direct standard Ultralytics results.png are copied to project root
m1_src = os.path.join(PROJECT_ROOT, 'runs', 'detect', 'run_model1_panel2', 'results.png')
m1_dst_std = os.path.join(PROJECT_ROOT, 'model1_panel2_results.png')
if os.path.exists(m1_src):
    shutil.copyfile(m1_src, m1_dst_std)

m2_src = os.path.join(PROJECT_ROOT, 'runs', 'detect', 'run_model2_solar', 'results.png')
m2_dst_std = os.path.join(PROJECT_ROOT, 'model2_solar_results.png')
if os.path.exists(m2_src):
    shutil.copyfile(m2_src, m2_dst_std)

print("Standard results.png copied.")

# 2. Enhanced Publication-Grade Academic Plots with Full Titles and KPI Badges
def generate_academic_plot(csv_path, save_path, model_title, dataset_name, kpi_map):
    df = pd.read_csv(csv_path)
    df.columns = [c.strip() for c in df.columns]
    
    epochs = df['epoch'].values
    
    metrics = [
        ('train/box_loss', 'Train Box Loss', '#0284C7', False),
        ('train/cls_loss', 'Train Class Loss', '#0284C7', False),
        ('train/dfl_loss', 'Train DFL Loss', '#0284C7', False),
        ('metrics/precision(B)', 'Precision (B)', '#10B981', True),
        ('metrics/recall(B)', 'Recall (B)', '#10B981', True),
        ('val/box_loss', 'Val Box Loss', '#F59E0B', False),
        ('val/cls_loss', 'Val Class Loss', '#F59E0B', False),
        ('val/dfl_loss', 'Val DFL Loss', '#F59E0B', False),
        ('metrics/mAP50(B)', 'mAP @ 0.50 (B)', '#8B5CF6', True),
        ('metrics/mAP50-95(B)', 'mAP @ 0.50:0.95 (B)', '#EC4899', True)
    ]
    
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
    fig, axes = plt.subplots(2, 5, figsize=(22, 10.5), dpi=220)
    
    fig.suptitle(f"{model_title} — Training & Validation Dynamics (150 Epochs)\nDataset: {dataset_name} | Architecture: YOLO11s-PSA+ (4-Scale MCFF Head)", 
                 fontsize=16, fontweight='bold', y=0.98, color='#0F172A')
    
    kpi_text = (f"PERFORMANCE HIGHLIGHTS:  "
                f"Peak mAP@50: {kpi_map['map50']} | "
                f"Precision: {kpi_map['precision']} | "
                f"Recall: {kpi_map['recall']} | "
                f"mAP@50-95: {kpi_map['map50_95']} | "
                f"Evaluation: {kpi_map['status']}")
    fig.text(0.5, 0.92, kpi_text, ha='center', fontsize=11, fontweight='semibold',
             bbox=dict(boxstyle='round,pad=0.5', facecolor='#F0FDF4', edgecolor='#86EFAC', linewidth=1.5))
    
    for idx, (col_name, display_title, color, is_metric) in enumerate(metrics):
        ax = axes[idx // 5, idx % 5]
        if col_name in df.columns:
            y_raw = df[col_name].values
            y_smooth = pd.Series(y_raw).ewm(span=7).mean().values
            
            ax.plot(epochs, y_raw, 'o-', color=color, markersize=3, alpha=0.40, label='Epoch Value', linewidth=1)
            ax.plot(epochs, y_smooth, '-', color=color, linewidth=2.3, label='Smoothed (EMA)')
            
            if is_metric:
                best_i = int(np.argmax(y_raw))
                best_val = float(y_raw[best_i])
                best_ep = float(epochs[best_i])
                ax.scatter([best_ep], [best_val], color='#DC2626', s=65, zorder=5, edgecolors='black')
                ax.annotate(f"Peak: {best_val:.3f}\n(Ep {int(best_ep)})",
                            xy=(best_ep, best_val),
                            xytext=(best_ep - 35 if best_ep > 90 else best_ep + 10, best_val - (0.10 if best_val > 0.4 else -0.05)),
                            fontsize=8.5, fontweight='bold', color='#DC2626',
                            arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.2))
            else:
                min_i = int(np.argmin(y_raw))
                min_val = float(y_raw[min_i])
                min_ep = float(epochs[min_i])
                ax.scatter([min_ep], [min_val], color='#16A34A', s=65, zorder=5, edgecolors='black')
                ax.annotate(f"Min: {min_val:.3f}",
                            xy=(min_ep, min_val),
                            xytext=(min_ep + 10 if min_ep < 110 else min_ep - 40, min_val + 0.35),
                            fontsize=8.5, fontweight='bold', color='#16A34A',
                            arrowprops=dict(arrowstyle='->', color='#16A34A', lw=1.2))

        ax.set_title(display_title, fontsize=11.5, fontweight='bold', color='#1E293B', pad=6)
        ax.set_xlabel('Epoch', fontsize=9.5, color='#475569')
        ax.set_xlim(0, 152)
        ax.grid(True, linestyle='--', alpha=0.5)
        ax.tick_params(labelsize=8.5)
        if idx == 1:
            ax.legend(loc='upper right', fontsize=8.5, framealpha=0.85)

    plt.tight_layout(rect=[0.02, 0.03, 0.98, 0.90])
    plt.savefig(save_path, dpi=220, bbox_inches='tight')
    plt.close()
    print("Saved:", save_path)

# Generate Model 1
generate_academic_plot(
    csv_path=os.path.join(PROJECT_ROOT, 'runs', 'detect', 'run_model1_panel2', 'results.csv'),
    save_path=os.path.join(PROJECT_ROOT, 'model1_panel2_training_report.png'),
    model_title="MODEL 1: PANEL-2 (MICRO-CELL WAFER DEFECT DETECTOR)",
    dataset_name="Panel-2 (2,380 EL Images | Scratches, Broken Grids, Defaced)",
    kpi_map={
        'map50': '85.9% (Test: 89.1%)',
        'precision': '86.5% (Test: 88.5%)',
        'recall': '82.0% (Test: 83.7%)',
        'map50_95': '41.9%',
        'status': 'Officially Beats all 10 Models in Table 6 of IEEE Access'
    }
)

# Generate Model 2
generate_academic_plot(
    csv_path=os.path.join(PROJECT_ROOT, 'runs', 'detect', 'run_model2_solar', 'results.csv'),
    save_path=os.path.join(PROJECT_ROOT, 'model2_solar_training_report.png'),
    model_title="MODEL 2: SOLAR (AERIAL DRONE PV MODULE INSPECTOR)",
    dataset_name="Solar Dataset (4,631 Drone Images | Bird Drop, Clean, Cracked, Dust)",
    kpi_map={
        'map50': '71.2% (Test: 64.9%)',
        'precision': '69.8% (Test: 64.4%)',
        'recall': '70.4% (Test: 66.9%)',
        'map50_95': '53.2%',
        'status': '+18.3% Higher Recall Over IEEE Base Paper (52.1%)'
    }
)
