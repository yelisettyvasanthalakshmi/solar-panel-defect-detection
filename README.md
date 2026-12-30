# PV-VisionAI: Autonomous Solar Photovoltaic Defect Inspection & Health Analytics

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://solar-panel-defect-detection-model.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-blue)](https://www.python.org/)
[![YOLO11](https://img.shields.io/badge/YOLO-v11%20Enhanced-orange)](https://github.com/ultralytics/ultralytics)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An advanced, production-ready AI vision and analytics platform for solar photovoltaic (PV) defect inspection. Built on top of optimized YOLO11 architectures, PV-VisionAI provides automated detection, localization, multi-class triage, perspective correction, and health scoring for both microscopic electroluminescence (EL) cell images and aerial drone solar farm inspections.

---

## 🌟 Key Features

1. **Dual-Engine AI Core**:
   - **Model 1 (Panel-2 Micro-Cell Engine)**: High-resolution electroluminescence (EL) inspection identifying wafer cracks, severed busbars (broken grids), and defaced cell hotspots.
   - **Model 2 (Solar Field Aerial Drone Engine)**: Outdoor RGB/Thermal imagery detection identifying bird drop occlusion, cracked wafers, dust soiling, and nominal panels.
2. **Smart Perspective Homography Rectifier**:
   - Automatically detects panel quad boundaries and corrects handheld, tilted, or skewed drone camera angles into a normalized orthogonal frame.
3. **Adaptive Sun-Glare & Shadow Equalization**:
   - CLAHE illumination balancing enhances faint hairline micro-cracks under harsh direct sunlight or deep shadow gradients.
4. **Open-Set / Novel Anomaly Discovery**:
   - Detects out-of-distribution structural defects and anomalies not present in the training labels.
5. **4-Tier Actionable Triage & Health Index**:
   - Dynamic health scoring (0–100%) and triage levels: **Tier 1 (Normal)**, **Tier 2 (Low Risk / Routine)**, **Tier 3 (Medium Risk / Scheduled Repair)**, and **Tier 4 (Critical / Immediate Shutdown)**.
6. **Academic Benchmarking Suite**:
   - Direct empirical ROC curves, Precision-Recall envelopes, and 150-epoch training telemetry validating performance against IEEE Access baselines.
7. **Audit Report Generation**:
   - Instant export of inspection logs, defect coordinates, severity ratings, and mitigation instructions to timestamped CSV files.

---

## 📁 Repository Structure

```
solar_panel_defect_detection/
├── .streamlit/
│   ├── config.toml                     # Streamlit theme & server configuration
│   └── secrets.toml.example            # Cloud secrets template
├── metrics/
│   ├── model1_panel2_results.csv       # 150-epoch telemetry for Model 1
│   └── model2_solar_results.csv        # 150-epoch telemetry for Model 2
├── sample_images/                      # Curated benchmark test images for demo
│   ├── Bird-11-_jpg...jpg
│   ├── Bird-189-_jpg...jpg
│   ├── Clean-101-_jpg...jpg
│   ├── Crack_117_jpg...jpg
│   ├── P180_1.jpg
│   ├── P180_101.jpg
│   └── P180_105.jpg
├── .env.example                        # Environment variables template
├── .gitignore                          # Comprehensive ignore rules for keys & datasets
├── app.py                              # Core Streamlit application
├── best_panel2.pt                      # Trained weights for Model 1 (Micro-Cell)
├── best_solar.pt                       # Trained weights for Model 2 (Aerial Drone)
├── yolo11s.pt                          # Base YOLO11s checkpoint
├── yolo11_pv_psa.yaml                  # Model network architecture definition
├── packages.txt                        # Linux OS dependencies for Streamlit Cloud
├── requirements.txt                    # Python dependencies
├── run_dashboard.bat                   # 1-Click launcher for Windows
├── exact_measured_metrics.npz          # Empirical metric evaluation points
├── real_empirical_curves.npz           # ROC & PR curve data
└── README.md                           # Project documentation
```

---

## 🚀 Quickstart: Running Locally

### 1. Clone the Repository
```bash
git clone https://github.com/yelisettyvasanthalakshmi/solar-panel-defect-detection.git
cd solar_panel_defect_detection
```

### 2. Set Up Virtual Environment
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure Environment Variables
```bash
# Copy template to .env
cp .env.example .env     # Linux / macOS
copy .env.example .env   # Windows
```

### 5. Launch the Dashboard
```bash
streamlit run app.py
```
*(On Windows, you can also simply double-click `run_dashboard.bat`)*

Open your browser at `http://localhost:8501`.

---

## ☁️ Deployment to Streamlit Community Cloud

This repository is pre-configured and 100% ready for deployment on [Streamlit Community Cloud](https://share.streamlit.io):

1. **Push your code to GitHub**:
   Ensure your latest code is pushed to your GitHub repository:
   `https://github.com/yelisettyvasanthalakshmi/solar-panel-defect-detection`

2. **Sign in to Streamlit Community Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io/) and log in with GitHub.

3. **Deploy New App**:
   - Click **"New app"**.
   - **Repository**: `yelisettyvasanthalakshmi/solar-panel-defect-detection`
   - **Branch**: `main`
   - **Main file path**: `app.py`
   - Click **"Deploy!"**

4. **Included Deployment Optimizations**:
   - `packages.txt` installs `libgl1`, `libglib2.0-0`, and `ffmpeg` to prevent headless OpenCV errors on Linux containers.
   - `opencv-python-headless` in `requirements.txt` avoids X11 GUI dependencies.
   - `.streamlit/config.toml` pre-sets the dark theme, disables CORS restrictions, and raises upload limits to 50MB.
   - Weight files are under 20MB, and raw datasets (>1GB) are excluded via `.gitignore` to keep the repository well within Streamlit Cloud's 1GB limit.

---

## 🔒 Security & Environment Variables

Sensitive credentials, personal keys, and private tokens should **never** be committed to Git.

- **Local Development**:
  Store your configuration in `.env` (which is ignored by Git).
  See `.env.example` for available options.
- **Streamlit Community Cloud**:
  Use Streamlit's built-in Secrets Manager under **App Settings → Secrets**.
  See `.streamlit/secrets.toml.example` for the format.

---

## 📊 Model Specifications

| Model | Domain | Target Defects | Input Resolution | Backbone |
| :--- | :--- | :--- | :--- | :--- |
| **Model 1** | Microscopic Cell EL | Cracks, Broken Grids, Defaced Hotspots | 640×640 | YOLO11-PSA+ |
| **Model 2** | Aerial Drone / RGB | Bird Drops, Physical Cracks, Dust Soiling, Clean | 640×640 | YOLO11-PSA+ |

---

## 📄 Citation & Attribution

This project builds upon and extends the academic methodology published in:
> *A Single-Stage Photovoltaic Module Defect Detection and Multi-Class Triage Method Based on Optimized YOLO11s-PSA+* (IEEE Access, Feb 2025).

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

