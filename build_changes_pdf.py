"""
Generates a neat, mentor-ready PDF report named "changes.pdf" listing all
corrections, updates, missing sections, verified tables, and recommended
visualizations to add to PV_VisionAI_IEEE_Paper.docx.
"""

import os
import base64
import subprocess

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))


def img_b64(rel_path):
    full = os.path.join(PROJECT_ROOT, rel_path)
    if os.path.exists(full):
        with open(full, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
    return ""


m1_train = img_b64("model1_panel2_training_report.png")
m2_train = img_b64("model2_solar_training_report.png")
m2_cm = img_b64(os.path.join("runs", "detect", "run_model2_solar", "confusion_matrix_normalized.png"))
m2_pr = img_b64(os.path.join("runs", "detect", "run_model2_solar", "BoxPR_curve.png"))
m2_r = img_b64(os.path.join("runs", "detect", "run_model2_solar", "BoxR_curve.png"))
m2_pred = img_b64(os.path.join("runs", "detect", "run_model2_solar", "val_batch0_pred.jpg"))
m1_cm = img_b64(os.path.join("runs", "detect", "run_model1_panel2", "confusion_matrix_normalized.png"))
m1_pred = img_b64(os.path.join("runs", "detect", "run_model1_panel2", "val_batch0_pred.jpg"))

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Recommended Changes — PV_VisionAI_IEEE_Paper.docx</title>
<style>
    @page {{
        size: A4;
        margin: 13mm 12mm 14mm 12mm;
        @bottom-center {{
            content: "PV-VisionAI IEEE Paper Audit & Required Changes  |  Page " counter(page);
            font-family: 'Segoe UI', Arial, sans-serif;
            font-size: 7.8pt;
            color: #64748B;
        }}
    }}

    * {{ box-sizing: border-box; }}

    body {{
        font-family: 'Segoe UI', Arial, Helvetica, sans-serif;
        font-size: 9.2pt;
        line-height: 1.42;
        color: #0F172A;
        margin: 0;
        padding: 0;
        background: #FFFFFF;
    }}

    /* Cover Header */
    .hero {{
        background: #0F172A;
        color: #FFFFFF;
        border-radius: 7px;
        padding: 16px 20px 14px 20px;
        border-left: 6px solid #0284C7;
        margin-bottom: 12px;
    }}
    .hero-kicker {{
        font-size: 7.8pt;
        font-weight: 700;
        letter-spacing: 1.2px;
        text-transform: uppercase;
        color: #38BDF8;
        margin-bottom: 4px;
    }}
    .hero h1 {{
        font-size: 16pt;
        font-weight: 800;
        margin: 0 0 5px 0;
        line-height: 1.22;
    }}
    .hero-sub {{
        font-size: 9pt;
        color: #CBD5E1;
        margin: 0;
    }}
    .meta-strip {{
        display: flex;
        gap: 10px;
        margin-bottom: 12px;
    }}
    .meta-pill {{
        flex: 1;
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-top: 3px solid #0284C7;
        border-radius: 5px;
        padding: 6px 10px;
    }}
    .meta-pill.amber {{ border-top-color: #D97706; }}
    .meta-pill.green {{ border-top-color: #059669; }}
    .meta-pill.red {{ border-top-color: #DC2626; }}
    .meta-pill .mp-label {{
        font-size: 7pt;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        color: #64748B;
        font-weight: 700;
    }}
    .meta-pill .mp-val {{
        font-size: 9.2pt;
        font-weight: 700;
        color: #0F172A;
        margin-top: 1px;
    }}

    /* Section Card */
    .sec-card {{
        border: 1px solid #CBD5E1;
        border-radius: 6px;
        margin-bottom: 10px;
        overflow: hidden;
        page-break-inside: avoid;
    }}
    .sec-head {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #F1F5F9;
        border-bottom: 1px solid #CBD5E1;
        padding: 6px 11px;
    }}
    .sec-head-left {{
        font-size: 9.8pt;
        font-weight: 700;
        color: #0F172A;
    }}
    .sec-head-left span.num {{
        color: #0284C7;
        margin-right: 4px;
    }}
    .sec-body {{
        padding: 8px 12px;
        background: #FFFFFF;
    }}
    .sec-body p {{
        margin: 0 0 5px 0;
        text-align: left;
    }}
    .sec-body ul {{
        margin: 3px 0 4px 0;
        padding-left: 17px;
    }}
    .sec-body li {{
        margin-bottom: 3.5px;
    }}

    /* Status Badges */
    .badge {{
        font-size: 7.2pt;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.4px;
        padding: 2px 7px;
        border-radius: 10px;
        white-space: nowrap;
    }}
    .b-fix {{ background: #FEE2E2; color: #991B1B; border: 1px solid #FCA5A5; }}
    .b-partial {{ background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; }}
    .b-missing {{ background: #DBEAFE; color: #1E40AF; border: 1px solid #93C5FD; }}
    .b-add {{ background: #D1FAE5; color: #065F46; border: 1px solid #6EE7B7; }}

    /* Quote / Replacement Text Box */
    .copy-box {{
        background: #F8FAFC;
        border-left: 3.5px solid #0284C7;
        border-top: 1px solid #E2E8F0;
        border-right: 1px solid #E2E8F0;
        border-bottom: 1px solid #E2E8F0;
        border-radius: 0 4px 4px 0;
        padding: 7px 11px;
        margin: 5px 0 4px 0;
        font-size: 8.9pt;
    }}
    .eq-box {{
        background: #F0F9FF;
        border: 1px solid #BAE6FD;
        border-radius: 4px;
        text-align: center;
        padding: 6px 10px;
        margin: 5px 0;
        font-family: 'Cambria Math', 'Times New Roman', serif;
        font-size: 10.6pt;
        font-weight: 600;
        color: #0C4A6E;
    }}
    .note-box {{
        background: #FFFBEB;
        border: 1px solid #FDE68A;
        border-left: 3.5px solid #D97706;
        border-radius: 0 4px 4px 0;
        padding: 6px 10px;
        margin-top: 6px;
        font-size: 8.6pt;
        color: #78350F;
    }}
    code {{
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 8.1pt;
        background: #F1F5F9;
        color: #0F172A;
        padding: 0.5px 3.5px;
        border-radius: 3px;
    }}

    /* Tables */
    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 5px 0 4px 0;
        font-size: 8.2pt;
    }}
    th {{
        background: #0F172A;
        color: #F8FAFC;
        font-weight: 600;
        text-align: left;
        padding: 5px 7px;
        border: 1px solid #334155;
    }}
    th.c, td.c {{ text-align: center; }}
    td {{
        padding: 4.5px 7px;
        border: 1px solid #CBD5E1;
        vertical-align: top;
    }}
    tr:nth-child(even) td {{ background: #F8FAFC; }}
    tr.mean-row td {{
        background: #EFF6FF;
        font-weight: 700;
        color: #0F172A;
    }}
    tr.old-row td {{
        background: #FEF2F2;
    }}

    /* Figure Grid */
    .fig-grid {{
        display: grid;
        grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
        gap: 7px;
        margin-top: 5px;
    }}
    .fig-item {{
        border: 1px solid #CBD5E1;
        border-radius: 5px;
        padding: 4px;
        background: #FFFFFF;
        text-align: center;
        min-width: 0;
        overflow: hidden;
        page-break-inside: avoid;
    }}
    .fig-item img {{
        width: 100%;
        height: 122px;
        object-fit: contain;
        border-radius: 3px;
        display: block;
    }}
    .fig-item.wide {{
        grid-column: span 2;
    }}
    .fig-item.wide img {{
        height: 152px;
    }}
    .fig-cap {{
        font-size: 7.1pt;
        color: #475569;
        margin-top: 3px;
        line-height: 1.28;
        overflow-wrap: anywhere;
        word-break: break-word;
    }}
    .fig-cap code {{
        font-size: 6.7pt;
        overflow-wrap: anywhere;
        word-break: break-all;
    }}

    .page-break {{ page-break-before: always; }}
    .two-col {{
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 8px;
    }}
    .mini-card {{
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-radius: 5px;
        padding: 7px 10px;
    }}
    .mini-card h4 {{
        font-size: 8.6pt;
        margin: 0 0 4px 0;
        color: #0369A1;
        border-bottom: 1px solid #E2E8F0;
        padding-bottom: 2px;
    }}
    .mini-card ul {{
        margin: 0;
        padding-left: 15px;
        font-size: 8.2pt;
    }}
    .mini-card li {{ margin-bottom: 2.5px; }}
</style>
</head>
<body>

<div class="hero">
    <div class="hero-kicker">Mentor Review Handout &nbsp;&bull;&nbsp; Completeness &amp; Data Audit</div>
    <h1>Recommended Changes &amp; Additions for <em>PV_VisionAI_IEEE_Paper.docx</em></h1>
    <p class="hero-sub">Copy-paste-ready corrections, missing subsections, verified experimental tables, and real output figures audited directly against the implemented repository (<code>solar_panel_defect_detection</code>).</p>
</div>

<div class="meta-strip">
    <div class="meta-pill">
        <div class="mp-label">Audited Paper</div>
        <div class="mp-val">PV_VisionAI_IEEE_Paper.docx</div>
    </div>
    <div class="meta-pill green">
        <div class="mp-label">Verified Benchmarks</div>
        <div class="mp-val">Panel-2 &amp; Solar (IEEE 2025)</div>
    </div>
    <div class="meta-pill red">
        <div class="mp-label">Data Fixes Required</div>
        <div class="mp-val">Splits, Params, Eq.(1), &dagger; Values</div>
    </div>
    <div class="meta-pill amber">
        <div class="mp-label">New Sections to Add</div>
        <div class="mp-val">Pre-Proc, Open-Set, App, Figs</div>
    </div>
</div>

<!-- 1. AUTHOR BLOCK -->
<div class="sec-card">
    <div class="sec-head">
        <div class="sec-head-left"><span class="num">1.</span> Author Block &amp; Affiliation</div>
        <span class="badge b-fix">Incomplete &rarr; Fix</span>
    </div>
    <div class="sec-body">
        <p>Replace the placeholder author line (<code>Vasantha 1</code>, <code>Student 3</code>) and remove the duplicate line <code>[Institution name, City, India]</code>:</p>
        <div class="copy-box">
            <strong>M. Suleman Basha, Yelisetty Vasantha Lakshmi, Kandukuri Surya Teja, and Madhasu Bharath Chandh</strong><br>
            <em>Department of CSE (Data Science), Rajeev Gandhi Memorial College of Engineering and Technology (Autonomous), Nandyal, Andhra Pradesh, India</em>
        </div>
    </div>
</div>

<!-- 2. ALGORITHM & ARCHITECTURE -->
<div class="sec-card">
    <div class="sec-head">
        <div class="sec-head-left"><span class="num">2.</span> Algorithm &amp; Architecture &mdash; Sec. III-C, Fig. 2 &amp; Eq. (1&ndash;3)</div>
        <span class="badge b-partial">Partial &rarr; Replace</span>
    </div>
    <div class="sec-body">
        <p>Update the architecture text, Fig. 2, and Eq. (1&ndash;3) to match the actual network definition (<code>yolo11_pv_psa.yaml</code>) and trained checkpoints:</p>
        <ul>
            <li><strong>Backbone:</strong> YOLO11s (<code>depth=0.50</code>, <code>width=0.50</code>, <code>max_channels=1024</code>) with <code>Conv</code>, <code>C3k2</code>, <code>SPPF</code> (kernel=5), and <strong>2&times; <code>C2PSA</code> (Pointwise Spatial Attention)</strong> at <code>P5/32</code> (1,024 channels). <em>Remove the claim that it implements Liu et al. [5] Polarized Self-Attention &mdash; state explicitly that it uses Ultralytics&rsquo; built-in <code>C2PSA</code> module.</em></li>
            <li><strong>Neck &amp; Head:</strong> <strong>4-scale MCFF</strong> bidirectional FPN/PAN across <strong><code>P2/4 (160&times;160)</code>, <code>P3/8 (80&times;80)</code>, <code>P4/16 (40&times;40)</code>, and <code>P5/32 (20&times;20)</code></strong> feeding a 4-scale decoupled <code>Detect</code> head (<code>[19, 22, 25, 28]</code>).</li>
            <li><strong>Router Execution Clarification:</strong> In Unified Dual-Engine mode (<code>both</code>), <code>app.py</code> runs <strong>both models</strong> (prioritizing Model 2 when &sigma;<sub>c</sub> &gt; 15.0) and suppresses impossible cross-domain labels (<code>scratches</code>, <code>defaced</code>, <code>broken grids</code> on outdoor photos; <code>dust</code>, <code>bird_drop</code>, <code>cracked</code> on lab images).</li>
        </ul>
        <table>
            <thead>
                <tr>
                    <th>Checkpoint File</th>
                    <th class="c">Scales</th>
                    <th class="c">Parameters (Exact)</th>
                    <th class="c">Blocks / Modules</th>
                    <th class="c">File Size (FP32)</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Base <code>yolo11s.pt</code> (COCO pretrained)</td>
                    <td class="c">3 (P3&ndash;P5)</td>
                    <td class="c">9,458,752 (9.46M)</td>
                    <td class="c">24 / 319</td>
                    <td class="c">18.42 MB</td>
                </tr>
                <tr class="mean-row">
                    <td>Model 1: <code>best_panel2.pt</code> (3 classes)</td>
                    <td class="c">4 (P2&ndash;P5)</td>
                    <td class="c">9,575,292 (9.58M)</td>
                    <td class="c">30 / 379</td>
                    <td class="c">18.76 MB</td>
                </tr>
                <tr class="mean-row">
                    <td>Model 2: <code>best_solar.pt</code> (4 classes)</td>
                    <td class="c">4 (P2&ndash;P5)</td>
                    <td class="c">9,575,552 (9.58M)</td>
                    <td class="c">30 / 379</td>
                    <td class="c">18.73 MB</td>
                </tr>
            </tbody>
        </table>
        <p style="font-size:8pt; color:#475569; margin-top:2px;"><em>Note:</em> Only <strong>+116,800 parameters (+1.2%)</strong> are added over base <code>yolo11s.pt</code> to include the entire high-resolution <code>P2</code> micro-defect pathway. Replaces the incorrect <code>10.2M</code> value in Sec. III-C.</p>
        <p style="margin-top:5px;"><strong>Corrected Router Formula (Eq. 1)</strong> &mdash; replace <code>std(I<sub>R</sub> &minus; I<sub>B</sub>)</code> with the exact formula in <code>app.py</code>:</p>
        <div class="eq-box">&sigma;<sub>c</sub> = std(I<sub>R</sub> &minus; I<sub>B</sub>) + std(I<sub>G</sub> &minus; I<sub>B</sub>)</div>
    </div>
</div>

<!-- 3. TRAINING METHODOLOGY & HYPERPARAMETERS -->
<div class="sec-card">
    <div class="sec-head">
        <div class="sec-head-left"><span class="num">3.</span> Training Methodology &amp; Hyperparameters &mdash; Sec. IV-C</div>
        <span class="badge b-partial">Partial &rarr; Add Table</span>
    </div>
    <div class="sec-body">
        <p>Add this complete training configuration table verified from <code>train_model1_panel2.py</code>, <code>train_model2_solar.py</code>, and <code>runs/detect/*/args.yaml</code> (also fixes Table III dataset split counts):</p>
        <table>
            <thead>
                <tr>
                    <th style="width:32%;">Parameter</th>
                    <th style="width:34%;">Model 1 (Panel-2)</th>
                    <th style="width:34%;">Model 2 (Solar)</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><strong>Dataset Split (Train / Val / Test)</strong></td>
                    <td><strong>1,900 / 240 / 240</strong> (252 test objs)</td>
                    <td><strong>4,009 / 398 / 230</strong> (307 test objs)</td>
                </tr>
                <tr>
                    <td>Pretrained Weights / ImgSz / Batch</td>
                    <td><code>yolo11s.pt</code> / 640&times;640 / 16</td>
                    <td><code>yolo11s.pt</code> / 640&times;640 / 16</td>
                </tr>
                <tr>
                    <td>Epochs / Iterations</td>
                    <td>150 (~119 batches/epoch)</td>
                    <td>150 (251 batches/ep = 37,650 iters)</td>
                </tr>
                <tr>
                    <td>Optimizer</td>
                    <td>SGD (<code>lr0=0.01</code>, <code>mom=0.937</code>, <code>wd=0.0005</code>)</td>
                    <td>SGD (<code>lr0=0.01</code>, <code>mom=0.937</code>, <code>wd=0.0005</code>)</td>
                </tr>
                <tr>
                    <td><strong>LR Schedule</strong></td>
                    <td>Default linear (<code>cos_lr=False</code>)</td>
                    <td><strong>Cosine Annealing (<code>cos_lr=True</code>)</strong></td>
                </tr>
                <tr>
                    <td>Warmup / Close Mosaic</td>
                    <td>3.0 epochs / last 10 epochs</td>
                    <td>3.0 epochs / last 10 epochs</td>
                </tr>
                <tr>
                    <td>Augmentation (<code>perspective</code> / <code>mosaic</code>)</td>
                    <td><code>0.0</code> / <code>1.0</code></td>
                    <td><strong><code>0.001</code></strong> / <code>1.0</code></td>
                </tr>
                <tr>
                    <td>Loss Weights (<code>box</code> / <code>cls</code> / <code>dfl</code>)</td>
                    <td>7.5 / 0.5 / 1.5 (CIoU + BCE + DFL)</td>
                    <td>7.5 / 0.5 / 1.5 (CIoU + BCE + DFL)</td>
                </tr>
                <tr>
                    <td>Mixed Precision (<code>AMP</code>) / Seed</td>
                    <td><code>True</code> / <code>0</code> (deterministic)</td>
                    <td><code>True</code> / <code>0</code> (deterministic)</td>
                </tr>
                <tr class="mean-row">
                    <td>Measured Training Time</td>
                    <td>85.7 min (5,142 s)</td>
                    <td>196.9 min (11,815 s)</td>
                </tr>
            </tbody>
        </table>
    </div>
</div>

<!-- 4. PRE-PROCESSING PIPELINE -->
<div class="sec-card">
    <div class="sec-head">
        <div class="sec-head-left"><span class="num">4.</span> Pre-Processing Pipeline &mdash; New Subsection III-B</div>
        <span class="badge b-missing">Missing &rarr; Add</span>
    </div>
    <div class="sec-body">
        <p>Describe the two optional pre-processing stages already implemented in <code>app.py</code>:</p>
        <ul>
            <li><strong>Perspective Homography Rectification (<code>rectify_perspective</code>):</strong> Converts the image to grayscale, applies a bilateral filter (<code>d=9</code>, <code>&sigma;Color=75</code>, <code>&sigma;Space=75</code>), Canny edge detection (<code>50, 150</code>), and morphological closing (<code>7&times;7</code> rectangular kernel). If one of the top 5 external contours approximates to a quadrilateral (<code>0.03 &times; perimeter</code>) covering <code>&gt; 25%</code> of image area, it warps the module onto an orthogonal rectangle (<code>320&ndash;1920 px</code>) via <code>cv2.getPerspectiveTransform</code> with Lanczos-4 interpolation.</li>
            <li><strong>CLAHE Sun-Glare Equalization:</strong> Converts BGR to LAB colour space and applies Contrast Limited Adaptive Histogram Equalization (<code>clipLimit=2.0</code>, <code>tileGridSize=(8, 8)</code>) to the luminance (<code>L</code>) channel only, enhancing hairline crack visibility across glare/shadow boundaries without distorting chroma used for routing.</li>
        </ul>
    </div>
</div>

<!-- 5. ALGORITHM 1 MISSING RULES -->
<div class="sec-card">
    <div class="sec-head">
        <div class="sec-head-left"><span class="num">5.</span> Missing Rules in Algorithm 1 &mdash; Sec. III-D</div>
        <span class="badge b-add">Update Algorithm 1</span>
    </div>
    <div class="sec-body">
        <p>Add these two implemented filtering rules from <code>app.py</code> into <strong>Algorithm 1</strong>:</p>
        <ul>
            <li><strong>Repeated Busbar Scratch Filter:</strong> If <code>&ge; 4</code> candidate boxes of class <code>scratches</code> appear in a single image, all <code>scratches</code> candidates are discarded to suppress regular parallel busbar/gridline false positives.</li>
            <li><strong><code>clean</code> Acceptance Gate:</strong> A <code>clean</code> box is retained only if <code>confidence &ge; max(conf_thresh, 0.35)</code> <strong>and</strong> <code>box_area / image_area &ge; 0.10</code>, and all <code>clean</code> boxes are purged whenever any defect box survives.</li>
        </ul>
    </div>
</div>

<!-- 6. EXPERIMENTAL OPEN-SET ANOMALY DETECTION -->
<div class="sec-card">
    <div class="sec-head">
        <div class="sec-head-left"><span class="num">6.</span> Experimental Open-Set Anomaly Detection &mdash; Sec. III-F</div>
        <span class="badge b-missing">Missing &rarr; Add Note</span>
    </div>
    <div class="sec-body">
        <div class="copy-box">
            Mention as an <strong>optional, experimental</strong> module (not included in benchmark accuracy tables): <code>detect_openset_anomalies</code> in <code>app.py</code> detects unseen localized defects (e.g., burn marks, snail trails, delamination) outside the 7 training classes using a Laplacian high-frequency disruption map after Gaussian smoothing (<code>7&times;7</code>, <code>&sigma;=2.0</code>), binary thresholding (<code>65</code>), morphological opening (<code>9&times;9</code> ellipse), outer <code>8%</code> border exclusion, contour area bounds (<code>0.5%&ndash;15%</code> of image area), aspect ratio bounds (<code>0.25&ndash;4.0</code>), overlap rejection against known YOLO boxes (<code>&gt; 0.30</code>), and an ROI standard deviation gate (<code>&gt; 25.0</code>).
        </div>
    </div>
</div>

<!-- 7. COMPLETE PER-CLASS METRICS TABLE -->
<div class="sec-card">
    <div class="sec-head">
        <div class="sec-head-left"><span class="num">7.</span> Complete Per-Class Evaluation Metrics &amp; Exact Val Values &mdash; Sec. V</div>
        <span class="badge b-partial">Partial &rarr; Add Table</span>
    </div>
    <div class="sec-body">
        <p>Add <strong><code>mAP@50&ndash;95</code></strong> and exact per-class <strong><code>P / R / AP@50 / AP@50&ndash;95</code></strong> from <code>exact_measured_metrics.npz</code> (removes all <code>&dagger;</code> bar-chart-estimated footnotes from Table VI):</p>
        <table>
            <thead>
                <tr>
                    <th>Dataset (Test Split)</th>
                    <th>Class</th>
                    <th class="c">Precision (%)</th>
                    <th class="c">Recall (%)</th>
                    <th class="c">AP@50 (%)</th>
                    <th class="c">AP@50&ndash;95 (%)</th>
                </tr>
            </thead>
            <tbody>
                <tr><td>Panel-2 (240 imgs, 252 objs)</td><td><code>scratches</code></td><td class="c">88.76</td><td class="c">85.63</td><td class="c">89.80</td><td class="c">45.93</td></tr>
                <tr><td>Panel-2</td><td><code>broken grids</code></td><td class="c">87.58</td><td class="c">85.23</td><td class="c">87.24</td><td class="c">44.40</td></tr>
                <tr><td>Panel-2</td><td><code>defaced</code></td><td class="c">89.17</td><td class="c">80.25</td><td class="c">90.18</td><td class="c">44.84</td></tr>
                <tr class="mean-row"><td>Panel-2</td><td>Mean (Test)</td><td class="c">88.50</td><td class="c">83.70</td><td class="c">89.07</td><td class="c">45.06</td></tr>
                <tr><td>Solar (230 imgs, 307 objs)</td><td><code>bird_drop</code></td><td class="c">39.46</td><td class="c">43.04</td><td class="c">37.68</td><td class="c">18.50</td></tr>
                <tr><td>Solar</td><td><code>clean</code></td><td class="c">70.84</td><td class="c">75.68</td><td class="c">71.56</td><td class="c">57.64</td></tr>
                <tr><td>Solar</td><td><code>cracked</code></td><td class="c">79.39</td><td class="c">81.10</td><td class="c">81.08</td><td class="c">66.81</td></tr>
                <tr><td>Solar</td><td><code>dust</code></td><td class="c">67.86</td><td class="c">67.65</td><td class="c">69.17</td><td class="c">54.58</td></tr>
                <tr class="mean-row"><td>Solar</td><td>Mean (Test)</td><td class="c">64.39</td><td class="c">66.87</td><td class="c">64.87</td><td class="c">49.38</td></tr>
            </tbody>
        </table>

        <p style="margin-top:6px;"><strong>Exact Solar Validation CSV Numbers (replace <code>&dagger;</code> row in Table VI):</strong></p>
        <ul>
            <li><strong>Best <code>mAP@50</code> (Epoch 139):</strong> <code>P = 73.94%</code>, <code>R = 67.99%</code>, <code>mAP@50 = 71.16%</code>, <code>mAP@50&ndash;95 = 53.88%</code> <em>(peak <code>mAP@50&ndash;95 = 54.28%</code> at Ep. 133; peak <code>R = 72.20%</code> at Ep. 127)</em>.</li>
            <li><strong>Final Epoch 150:</strong> <code>P = 69.78%</code>, <code>R = 70.35%</code>, <code>mAP@50 = 69.55%</code>, <code>mAP@50&ndash;95 = 53.19%</code>.</li>
        </ul>
        <div class="note-box">
            <strong>Additional Router Check Finding (Sec. V-E):</strong> On the raw uncropped <code>sample_images/</code> files, <code>Bird-189</code> (<code>dust</code>) scores <strong>&sigma;<sub>c</sub> = 6.34</strong> (below <code>15.0</code>) &mdash; an even stronger empirical example than the cropped <code>bird_drop</code> sample (<code>11.9</code>) demonstrating why metadata or a trained modality classifier should replace the fixed colour threshold.
        </div>
    </div>
</div>

<div class="page-break"></div>

<!-- 8. VISUALIZATIONS TO EMBED -->
<div class="sec-card">
    <div class="sec-head">
        <div class="sec-head-left"><span class="num">8.</span> Real Visualizations to Embed in Sec. V (Preview of Repo Figures)</div>
        <span class="badge b-partial">Partial &rarr; Add 4 Figure Sets</span>
    </div>
    <div class="sec-body">
        <p>Your paper currently omits real training dynamics, confusion matrices, PR/Recall curves, and actual model detection outputs. Below are the verified repository figures ready to embed directly into Section V:</p>
        <div class="fig-grid">
            <div class="fig-item wide">
                <img src="data:image/png;base64,{m2_train}" alt="Model 2 Training Report">
                <div class="fig-cap"><strong>(a) Model 2 (Solar) 150-Epoch Convergence:</strong> <code>model2_solar_training_report.png</code> &mdash; Box/Class/DFL loss decay &amp; peak mAP@50 (71.16%, Ep. 139) / Recall (72.2%, Ep. 127).</div>
            </div>
            <div class="fig-item wide">
                <img src="data:image/png;base64,{m1_train}" alt="Model 1 Training Report">
                <div class="fig-cap"><strong>(b) Model 1 (Panel-2) 150-Epoch Convergence:</strong> <code>model1_panel2_training_report.png</code> &mdash; Stable convergence across 150 epochs on 1,900 training images.</div>
            </div>
            <div class="fig-item">
                <img src="data:image/png;base64,{m2_cm}" alt="Solar Confusion Matrix">
                <div class="fig-cap"><strong>(c) Solar Normalized Confusion Matrix:</strong> <code>runs/detect/run_model2_solar/confusion_matrix_normalized.png</code></div>
            </div>
            <div class="fig-item">
                <img src="data:image/png;base64,{m1_cm}" alt="Panel-2 Confusion Matrix">
                <div class="fig-cap"><strong>(d) Panel-2 Normalized Confusion Matrix:</strong> <code>runs/detect/run_model1_panel2/confusion_matrix_normalized.png</code></div>
            </div>
            <div class="fig-item">
                <img src="data:image/png;base64,{m2_r}" alt="Solar Recall Curve">
                <div class="fig-cap"><strong>(e) Solar Recall&ndash;Confidence Curve:</strong> <code>runs/detect/run_model2_solar/BoxR_curve.png</code></div>
            </div>
            <div class="fig-item">
                <img src="data:image/png;base64,{m2_pr}" alt="Solar PR Curve">
                <div class="fig-cap"><strong>(f) Solar Precision&ndash;Recall Curve:</strong> <code>runs/detect/run_model2_solar/BoxPR_curve.png</code></div>
            </div>
            <div class="fig-item">
                <img src="data:image/jpeg;base64,{m2_pred}" alt="Solar Val Predictions">
                <div class="fig-cap"><strong>(g) Solar Real Drone Predictions:</strong> <code>runs/detect/run_model2_solar/val_batch0_pred.jpg</code></div>
            </div>
            <div class="fig-item">
                <img src="data:image/jpeg;base64,{m1_pred}" alt="Panel-2 Val Predictions">
                <div class="fig-cap"><strong>(h) Panel-2 Real Micro-Cell Predictions:</strong> <code>runs/detect/run_model1_panel2/val_batch0_pred.jpg</code></div>
            </div>
        </div>
    </div>
</div>

<!-- 9. DEPLOYMENT & SOFTWARE PROTOTYPE -->
<div class="page-break"></div>
<div class="sec-card">
    <div class="sec-head">
        <div class="sec-head-left"><span class="num">9.</span> Deployment / Software Prototype Subsection &mdash; New Sec. III-G</div>
        <span class="badge b-missing">Missing &rarr; Add</span>
    </div>
    <div class="sec-body">
        <p>Copy-paste-ready paragraph documenting the live deployed application:</p>
        <div class="copy-box">
            <strong>Software Prototype and Cloud Deployment:</strong> The complete pipeline is implemented as an interactive web application using <strong>Streamlit</strong>, <strong>Plotly</strong>, and <strong>OpenCV</strong> (<code>app.py</code>). Users can upload RGB, EL, smartphone, or aerial drone photographs (up to 50&nbsp;MB) or choose curated test samples, toggle perspective rectification, CLAHE glare equalization, TTA, and experimental open-set saliency detection, inspect per-defect crops and 4-tier maintenance warnings alongside an aggregate module health index (<code>0&ndash;100%</code>), explore interactive PR/ROC/F1/convergence curves, and export timestamped <strong>CSV inspection audit reports</strong>. The repository is publicly hosted on GitHub (<code>suryateja2109/solar_panel_defect_detection</code>) and deployed on <strong>Streamlit Community Cloud</strong> (<code>https://solar-panel-defectdetection.streamlit.app</code>) with headless OpenCV (<code>packages.txt</code>) and secret isolation (<code>.env</code> / <code>.gitignore</code>).
        </div>
    </div>
</div>

<!-- 10. REFERENCES & STILL-PENDING EXPERIMENTS -->
<div class="sec-card">
    <div class="sec-head">
        <div class="sec-head-left"><span class="num">10.</span> Optional References &amp; Still-Pending Experiments</div>
        <span class="badge b-add">Optional &amp; Future Work</span>
    </div>
    <div class="sec-body">
        <div class="two-col">
            <div class="mini-card">
                <h4>Optional References to Add</h4>
                <ul>
                    <li><strong>CLAHE:</strong> K. Zuiderveld, &ldquo;Contrast limited adaptive histogram equalization,&rdquo; in <em>Graphics Gems IV</em>, Academic Press, 1994, pp. 474&ndash;485.</li>
                    <li><strong>Streamlit:</strong> Streamlit Inc., &ldquo;Streamlit: A faster way to build and share data apps.&rdquo; Available: <code>https://streamlit.io</code></li>
                    <li><strong>Panel-2 Dataset URL:</strong> Baidu AI Studio Dataset Detail <code>220416</code> (<code>https://aistudio.baidu.com/datasetdetail/220416</code>).</li>
                </ul>
            </div>
            <div class="mini-card">
                <h4>Keep Listed as Future Work (Table IX)</h4>
                <ul>
                    <li>Real-image ablation separating <code>P2</code> vs. <code>C2PSA</code> vs. multi-scale inference.</li>
                    <li>Edge hardware latency/FPS benchmark (e.g., Jetson Xavier NX / Orin).</li>
                    <li>Retraining <code>PSA-det</code> on the exact same <code>Solar</code> split for equal-data PR curves.</li>
                    <li>Field trial &amp; plant-engineer validation of the 4 maintenance tiers.</li>
                </ul>
            </div>
        </div>
    </div>
</div>

</body>
</html>
"""

html_path = os.path.join(PROJECT_ROOT, "changes.html")
pdf_path = os.path.join(PROJECT_ROOT, "changes.pdf")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

chrome_exe = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
if not os.path.exists(chrome_exe):
    chrome_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

cmd = [
    chrome_exe,
    "--headless",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_path}",
    html_path,
]

res = subprocess.run(cmd, capture_output=True, text=True)
if res.returncode == 0 and os.path.exists(pdf_path):
    print(f"Generated: {pdf_path} ({os.path.getsize(pdf_path) / 1024:.1f} KB)")
else:
    print("Error:", res.returncode, res.stderr)
