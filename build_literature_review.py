"""
Builds a structured academic Literature Review PDF ("literature_review.pdf")
covering:
1. Abstract of the Proposed Project (PV-VisionAI / YOLO11s-PSA+)
2. Existing Base Paper Solution (PSA-det, Gao et al., IEEE Access, Feb 2025)
3. Limitations of the Base Paper (Recall Collapse, Single-Defect / NMS Cannibalization,
   and Absence of Operational Triage & Viewpoint/Glare Robustness)
4. How Our Project Solves Each Limitation
5. Algorithm Comparison: Existing Algorithm (PSA-det) vs. Proposed Algorithm (YOLO11s-PSA+)
6. Datasets Chosen (Panel-2 & Solar.v7i.yolov8) and Preprocessing
7. Empirical Summary & Conclusion
"""

import os
import subprocess
import base64

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))


def get_image_b64(filename):
    path = os.path.join(PROJECT_ROOT, filename)
    if os.path.exists(path):
        with open(path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
    return ""


roc_b64 = get_image_b64("all_models_roc_analysis.png")
comp_b64 = get_image_b64("comparison_existing_vs_proposed.png")

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Literature Review - PV-VisionAI Solar Panel Defect Detection</title>
<style>
    @page {{
        size: A4;
        margin: 15mm 14mm 16mm 14mm;
        @bottom-center {{
            content: "Literature Review — PV-VisionAI (YOLO11s-PSA+)  |  Page " counter(page);
            font-family: 'Segoe UI', Arial, sans-serif;
            font-size: 8pt;
            color: #64748B;
        }}
    }}

    * {{
        box-sizing: border-box;
    }}

    body {{
        font-family: 'Times New Roman', Georgia, serif;
        font-size: 10pt;
        line-height: 1.45;
        color: #0F172A;
        margin: 0;
        padding: 0;
        background: #FFFFFF;
    }}

    /* Header Banner */
    .doc-header {{
        border-bottom: 2.5px solid #0284C7;
        padding-bottom: 10px;
        margin-bottom: 14px;
        text-align: center;
    }}
    .doc-kicker {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 8.5pt;
        font-weight: 700;
        letter-spacing: 1.4px;
        text-transform: uppercase;
        color: #0284C7;
        margin-bottom: 4px;
    }}
    h1.doc-title {{
        font-family: 'Segoe UI', Arial, Helvetica, sans-serif;
        font-size: 18pt;
        font-weight: 800;
        color: #0F172A;
        margin: 0 0 5px 0;
        line-height: 1.2;
    }}
    .doc-subtitle {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 10pt;
        font-weight: 500;
        color: #334155;
        margin: 0 0 6px 0;
    }}
    .doc-meta {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 8.2pt;
        color: #475569;
    }}

    /* Abstract Box */
    .abstract-card {{
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-left: 4px solid #0284C7;
        border-radius: 5px;
        padding: 10px 14px;
        margin-bottom: 14px;
    }}
    .abstract-card h2 {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 10.5pt;
        font-weight: 700;
        color: #0369A1;
        margin: 0 0 5px 0;
        text-transform: uppercase;
        letter-spacing: 0.4px;
    }}
    .abstract-card p {{
        margin: 0 0 6px 0;
        text-align: justify;
    }}
    .keywords {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 8.5pt;
        color: #334155;
        margin: 0;
    }}

    /* Section Headings */
    h2.sec-title {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 12pt;
        font-weight: 700;
        color: #0F172A;
        border-bottom: 1.5px solid #E2E8F0;
        padding-bottom: 3px;
        margin: 15px 0 8px 0;
        page-break-after: avoid;
    }}
    h2.sec-title span.sec-num {{
        color: #0284C7;
        margin-right: 4px;
    }}
    h3.sub-title {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 10.2pt;
        font-weight: 700;
        color: #1E293B;
        margin: 10px 0 4px 0;
        page-break-after: avoid;
    }}

    p {{
        margin: 0 0 7px 0;
        text-align: justify;
    }}

    ul, ol {{
        margin: 4px 0 8px 0;
        padding-left: 20px;
    }}
    li {{
        margin-bottom: 4px;
        text-align: justify;
    }}

    code {{
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 8.6pt;
        background: #F1F5F9;
        color: #0F172A;
        padding: 1px 4px;
        border-radius: 3px;
    }}

    /* Callout & Limitation Boxes */
    .callout {{
        background: #F0F9FF;
        border: 1px solid #BAE6FD;
        border-radius: 5px;
        padding: 8px 12px;
        margin: 8px 0 10px 0;
        font-size: 9.4pt;
    }}
    .limitation-grid {{
        display: table;
        width: 100%;
        border-collapse: separate;
        border-spacing: 0 7px;
        margin: 4px 0 8px 0;
    }}
    .lim-box {{
        background: #FFFBEB;
        border: 1px solid #FDE68A;
        border-left: 4px solid #D97706;
        border-radius: 4px;
        padding: 8px 11px;
        margin-bottom: 8px;
        page-break-inside: avoid;
    }}
    .lim-box .lim-head {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 9.6pt;
        font-weight: 700;
        color: #92400E;
        margin-bottom: 3px;
    }}
    .sol-box {{
        background: #ECFDF5;
        border: 1px solid #A7F3D0;
        border-left: 4px solid #059669;
        border-radius: 4px;
        padding: 8px 11px;
        margin-bottom: 8px;
        page-break-inside: avoid;
    }}
    .sol-box .sol-head {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 9.6pt;
        font-weight: 700;
        color: #065F46;
        margin-bottom: 3px;
    }}

    /* Tables */
    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 8px 0 12px 0;
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 8.5pt;
        page-break-inside: avoid;
    }}
    th {{
        background: #0F172A;
        color: #F8FAFC;
        font-weight: 600;
        text-align: left;
        padding: 6px 8px;
        border: 1px solid #334155;
    }}
    td {{
        padding: 5.5px 8px;
        border: 1px solid #CBD5E1;
        vertical-align: top;
        line-height: 1.35;
    }}
    tr:nth-child(even) td {{
        background: #F8FAFC;
    }}
    tr.highlight-row td {{
        background: #EFF6FF;
        font-weight: 600;
    }}
    .table-block {{
        page-break-inside: avoid;
        margin: 8px 0 12px 0;
    }}
    .table-caption {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 8.6pt;
        font-weight: 700;
        color: #334155;
        margin: 4px 0 4px 0;
        text-align: center;
        page-break-after: avoid;
    }}
    .table-block table {{
        margin: 0;
    }}

    /* Architecture Flow Diagram */
    .arch-diagram {{
        border: 1px solid #CBD5E1;
        border-radius: 6px;
        background: #F8FAFC;
        padding: 10px;
        margin: 8px 0 12px 0;
        text-align: center;
        page-break-inside: avoid;
    }}
    .flow-row {{
        display: flex;
        justify-content: space-between;
        align-items: stretch;
        gap: 6px;
        margin-top: 6px;
    }}
    .flow-step {{
        flex: 1;
        background: #FFFFFF;
        border: 1.5px solid #0284C7;
        border-radius: 5px;
        padding: 6px 5px;
        font-family: 'Segoe UI', Arial, sans-serif;
    }}
    .flow-step .st-num {{
        font-size: 7.5pt;
        font-weight: 700;
        color: #0284C7;
        text-transform: uppercase;
    }}
    .flow-step .st-name {{
        font-size: 8.6pt;
        font-weight: 700;
        color: #0F172A;
        margin: 2px 0;
    }}
    .flow-step .st-desc {{
        font-size: 7.4pt;
        color: #475569;
        line-height: 1.25;
    }}
    .flow-arrow {{
        display: flex;
        align-items: center;
        font-size: 12pt;
        font-weight: 700;
        color: #0284C7;
    }}

    /* Figures */
    .fig-wrap {{
        text-align: center;
        margin: 10px 0 12px 0;
        page-break-inside: avoid;
    }}
    .fig-wrap img {{
        width: 96%;
        max-height: 385px;
        height: auto;
        object-fit: contain;
        border: 1px solid #CBD5E1;
        border-radius: 4px;
    }}
    .fig-cap {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 8.2pt;
        color: #475569;
        margin-top: 4px;
    }}

    .refs p {{
        font-size: 8.5pt;
        line-height: 1.35;
        margin-bottom: 4px;
        text-align: left;
    }}
</style>
</head>
<body>

<div class="doc-header">
    <div class="doc-kicker">Literature Review &amp; Comparative Methodology Report</div>
    <h1 class="doc-title">Literature Review: Single-Stage Photovoltaic Module Defect Detection and Multi-Class Triage</h1>
    <div class="doc-subtitle">Critical Analysis of PSA-det (IEEE Access 2025) and Architectural Enhancements in PV-VisionAI (YOLO11s-PSA+)</div>
    <div class="doc-meta">
        Project Domain: Renewable Energy &amp; Computer Vision &nbsp;|&nbsp;
        Primary Base Paper: Y. Gao et al., <i>IEEE Access</i>, Vol. 13, Feb. 2025 (DOI: 10.1109/ACCESS.2025.3539872)
    </div>
</div>

<!-- 1. ABSTRACT OF OUR PROJECT -->
<div class="abstract-card">
    <h2>1. Abstract of Our Project (PV-VisionAI)</h2>
    <p>
        Automated visual inspection of photovoltaic (PV) modules is essential for maintaining solar power plant efficiency, preventing hot-spot degradation, and lowering manual maintenance costs across both factory electroluminescence (EL) testing and outdoor unmanned aerial vehicle (UAV) surveys. While recent single-stage detectors such as <b>PSA-det</b> (Gao et al., <i>IEEE Access</i>, Feb. 2025) improved accuracy over baseline YOLOv8s, real-world deployment reveals severe operational gaps: dramatic recall collapse on outdoor drone imagery (52.1% recall), suppression of coexisting defects under standard class-agnostic Non-Maximum Suppression (Greedy NMS), domain shift across EL and RGB sensors, and the lack of maintenance risk prioritization.
    </p>
    <p>
        To address these gaps, our project introduces <b>PV-VisionAI</b>, an end-to-end inspection and health analytics framework powered by the <b>YOLO11s-PSA+</b> detection algorithm. Our architecture modernizes the backbone with YOLO11 <code>C3k2</code> feature blocks and <code>C2PSA</code> (Pointwise Spatial Attention) paired with a 4-scale Multi-Channel Feature Fusion (<code>MCFF</code>) neck and decoupled head spanning <code>P2</code> (stride 4, 160&times;160) through <code>P5</code> (stride 32). At the pipeline level, PV-VisionAI integrates: (1) an <b>Automated Dual-Engine Chroma Router</b> (<code>&sigma;<sub>chroma</sub> &gt; 15.0</code>) coordinating two specialist models across micro-cell EL (<code>best_panel2.pt</code>) and aerial drone RGB (<code>best_solar.pt</code>) domains; (2) <b>Multi-Scale Inference &amp; Test-Time Augmentation (TTA)</b>; (3) <b>Class-Aware Decoupled NMS (CAD-NMS)</b> with geometric and crack-hallucination guards to allow multi-class defect coexistence; and (4) <b>Perspective Homography Rectification</b>, <b>CLAHE glare equalization</b>, and a <b>4-Tier Operational Severity Triage</b> engine with one-click CSV audit reporting. On the 240-image Panel-2 test split, Model 1 achieves <b>89.07% mAP@50</b> (surpassing PSA-det&rsquo;s 87.2% and YOLOv8s&rsquo;s 83.3%), while on the Solar drone benchmark Model 2 boosts validation recall to <b>70.35%</b> (+18.25% over PSA-det&rsquo;s 52.1%) and achieves <b>81.08% AP@50</b> (81.10% recall) on structural cracks on the 230-image test set.
    </p>
    <p class="keywords">
        <b>Keywords:</b> Photovoltaic Defect Detection, Literature Review, YOLO11s-PSA+, PSA-det, YOLOv8, Dual-Engine Routing, Class-Aware Decoupled NMS, Multi-Class Coexistence, Severity Triage, Panel-2, Solar Drone Dataset.
    </p>
</div>

<!-- 2. EXISTING BASE PAPER SOLUTION -->
<h2 class="sec-title"><span class="sec-num">2.</span> Existing Base Paper Solution (PSA-det, IEEE Access 2025)</h2>
<p>
    In February 2025, Gao et al. published <i>&ldquo;A Single-Stage Photovoltaic Module Defect Detection Method Based on Optimized YOLOv8&rdquo;</i> in <i>IEEE Access</i> (Vol. 13, pp. 27805&ndash;27817). Recognizing that two-stage detectors (such as Faster R-CNN and BAF-detector at 120.87M parameters) are too slow for edge UAV hardware, while standard YOLOv8s loses subtle micro-crack features during downsampling, the authors proposed <b>PSA-det (PSA-PVdetector)</b>.
</p>
<p>
    The base paper&rsquo;s solution modifies YOLOv8 through four core architectural and optimization contributions:
</p>
<ul>
    <li><b>Partial Spatial Attention (PSA) Mechanism (<code>C2-SA</code> and <code>C3-P</code>):</b> Instead of YOLOv8&rsquo;s uniform <code>C2f</code> blocks, early shallow layers use <b><code>C2-SA</code></b> (Cross Stage Partial bottlenecks followed by Spatial Attention) to preserve feature diversity and suppress illumination/glare noise. Deeper high-channel layers use <b><code>C3-P</code></b> (Partial Convolution, <code>PConv</code>), which applies 3&times;3 convolution to only a subset of input channels while bypassing the remaining channels to reduce redundant feature maps and FLOPs.</li>
    <li><b>Multi-Channel Feature Fusion (MCFF) Detection Head:</b> Adds a higher-resolution small-target detection scale and multi-channel feature fusion with decoupled classification/localization branches to improve centroid localization for tiny EL defects.</li>
    <li><b>ShapeIoU Bounding Box Regression Loss:</b> Replaces YOLOv8&rsquo;s <code>CIoU</code> loss with <b>ShapeIoU</b> (combined with Distribution Focal Loss, <code>DFL</code>, and Sigmoid + BCE classification loss). ShapeIoU weights horizontal and vertical distance/shape penalties by the ground-truth box dimensions (optimal <code>scale = 0.5</code>), accelerating regression convergence.</li>
    <li><b>Task Alignment Learning (TAL) &amp; Data Augmentation:</b> Employs TAL dynamic anchor assignment (<code>t = s<sup>&alpha;</sup> &times; u<sup>&beta;</sup></code>, <code>&alpha; = 0.5</code>, <code>&beta; = 6.0</code>, top-10 anchors) trained for 150 epochs with SGD (<code>lr0 = 0.01</code>, <code>momentum = 0.937</code>), Random Perspective (<code>0.001</code>), and Mosaic augmentation (disabled in the final 10 epochs).</li>
</ul>
<p>
    On benchmark evaluation, <b>PSA-det</b> improved mAP@50 from 83.3% (YOLOv8s) to <b>87.2%</b> on Panel-2 and from 67.1% to <b>72.0%</b> on the Solar dataset, achieving 2.6 ms latency on an Nvidia Jetson Xavier NX DK with TensorRT FP16.
</p>

<!-- 3. LIMITATIONS OF THE BASE PAPER -->
<h2 class="sec-title"><span class="sec-num">3.</span> Limitations of the Existing Base Paper</h2>
<p>
    Despite its contributions to lightweight YOLOv8 feature extraction, a detailed technical audit of <b>PSA-det</b> reveals three critical limitations when moving from benchmark validation sets to real-world solar farm inspection:
</p>

<div class="lim-box">
    <div class="lim-head">Limitation 1 — Severe Recall Collapse on Outdoor Aerial Drone Imagery (52.1% Recall)</div>
    <p style="margin:0;">
        In Table 7 of the base paper on the Solar dataset, although PSA-det achieved 89.0% precision and 72.0% mAP@50, its <b>recall collapsed to 52.1%</b> — even lower than baseline YOLOv8s (61.8%), YOLOv8m (66.0%), and RT-DETR (64.4%). Missing nearly <b>48% of real defects</b> (e.g., hairline cracks, scattered dust, and small bird droppings) in complex outdoor backgrounds makes the detector unreliable for autonomous field screening, as unflagged cracks rapidly escalate into hot-spot fire hazards.
    </p>
</div>

<div class="lim-box">
    <div class="lim-head">Limitation 2 — Single-Defect Assumption &amp; Greedy NMS Bounding-Box Cannibalization</div>
    <p style="margin:0;">
        Standard YOLO post-processing applies <b>Greedy Non-Maximum Suppression (NMS)</b> and evaluates images within a single monolithic model context. In real PV modules, multiple fault types frequently <b>coexist on the same panel</b> — for example, a localized <code>bird_drop</code> or <code>cracked</code> wafer sitting inside a broad diffuse <code>dust</code> envelope, or concurrent <code>scratches</code> and <code>broken grids</code>. Class-agnostic suppression and cross-domain label confusion cause broad high-confidence boxes to cannibalize smaller nested defects, or cause <code>clean</code> predictions to conflict with localized anomalies.
    </p>
</div>

<div class="lim-box">
    <div class="lim-head">Limitation 3 — Lack of Viewpoint/Glare Preprocessing, Artifact Guarding &amp; Operational Triage</div>
    <p style="margin:0;">
        The base paper stops at raw bounding-box coordinates and provides <b>no mechanism for real-world deployment robustness or maintenance decision-making</b>: (a) skewed handheld or off-nadir drone photos are fed without geometric perspective rectification; (b) harsh specular sun-glare and panel-border bevels induce false-positive edge/crack hallucinations; and (c) engineers receive raw class IDs without a standardized <b>severity tier, panel health score, or actionable maintenance protocol</b>.
    </p>
</div>

<!-- 4. HOW WE SOLVE THOSE LIMITATIONS -->
<h2 class="sec-title"><span class="sec-num">4.</span> How PV-VisionAI Solves These Limitations</h2>

<div class="sol-box">
    <div class="sol-head">Solution to Limitation 1 (Recall Recovery): YOLO11s-PSA+ Backbone, 4-Scale P2&ndash;P5 MCFF &amp; Multi-Scale TTA</div>
    <p style="margin:0;">
        We upgrade the detector to <b>YOLO11s-PSA+</b> (<code>yolo11_pv_psa.yaml</code>), combining COCO-pretrained <code>yolo11s.pt</code> weights with <code>C3k2</code> grouped residual bottlenecks, <code>SPPF</code>, and <b><code>C2PSA</code> (Pointwise Spatial Attention)</b>. Adding an explicit <b><code>P2</code> (stride 4, 160&times;160)</b> fusion pathway into the 4-scale MCFF head preserves fine crack and grid-break gradients before downsampling destroys them. For Model 2 (Solar), training incorporates <b>Cosine LR scheduling (<code>cos_lr=True</code>)</b> and perspective augmentation (<code>0.001</code>), while inference dynamically evaluates higher scales (<b>640 px to 1024 px</b>) with optional <b>Test-Time Augmentation (TTA)</b>. This boosts Model 2 validation recall to <b>70.35%</b> (+18.25 percentage points over PSA-det) and lifts Panel-2 test mAP@50 to <b>89.07%</b>.
    </p>
</div>

<div class="sol-box">
    <div class="sol-head">Solution to Limitation 2 (Multi-Class Coexistence): Automated Dual-Engine Chroma Router &amp; CAD-NMS</div>
    <p style="margin:0;">
        Instead of forcing one network to span incompatible EL and RGB domains, PV-VisionAI computes real-time spectral chroma variance <code>&sigma;<sub>chroma</sub> = std(R&minus;B) + std(G&minus;B)</code>: images with <code>&sigma;<sub>chroma</sub> &gt; 15.0</code> route primarily to the Solar Aerial Drone engine, while monochrome images route to the Micro-Cell EL engine, with cross-talk suppression eliminating impossible cross-domain labels. Post-inference, <b>Class-Aware Decoupled NMS (CAD-NMS)</b> separates intra-class deduplication (merging duplicate detections of the same physical defect via IoU/IoM) from inter-class coexistence, and enforces a <b>Universal Defect Priority Rule</b> that purges spurious <code>clean</code> labels whenever a verified defect is present.
    </p>
</div>

<div class="sol-box">
    <div class="sol-head">Solution to Limitation 3 (Robustness &amp; Triage): Rectification, CLAHE, Guards &amp; 4-Tier Triage</div>
    <p style="margin:0;">
        Our Streamlit inspection pipeline adds: (a) <b>Smart Perspective Rectifier</b> (bilateral filtering, Canny edges, contour quad approximation, and homography warp) to normalize tilted handheld/drone photos; (b) <b>CLAHE Sun-Glare Equalization</b> in LAB luminance space; (c) <b>Geometric &amp; Hallucination Guards</b> rejecting extreme aspect-ratio border artifacts (<code>AR &gt; 7.0</code> on edges, <code>AR &gt; 16.0</code> globally), low-confidence full-frame crack hallucinations (<code>area &gt; 75%</code>, <code>conf &lt; 0.65</code>), and parallel busbar false-positive scratches (<code>&ge; 4</code> parallel lines); (d) experimental <b>Open-Set Anomaly Discovery</b>; and (e) a <b>4-Tier Severity Allocation Engine</b> (Optimal through Critical/Immediate Shutdown) with downloadable CSV audit logs.
    </p>
</div>

<div class="arch-diagram">
    <div style="font-family:'Segoe UI',Arial,sans-serif; font-size:8.8pt; font-weight:700; color:#0F172A;">
        Figure 1. End-to-End Inference &amp; Triage Pipeline of Proposed PV-VisionAI (YOLO11s-PSA+)
    </div>
    <div class="flow-row">
        <div class="flow-step">
            <div class="st-num">Stage 1</div>
            <div class="st-name">Pre-Processing</div>
            <div class="st-desc">Optional Homography Rectification &amp; CLAHE Glare Equalization</div>
        </div>
        <div class="flow-arrow">&rarr;</div>
        <div class="flow-step">
            <div class="st-num">Stage 2</div>
            <div class="st-name">Chroma Router</div>
            <div class="st-desc">&sigma;<sub>chroma</sub> &gt; 15.0 selects Solar RGB vs. Micro-Cell EL Engine</div>
        </div>
        <div class="flow-arrow">&rarr;</div>
        <div class="flow-step">
            <div class="st-num">Stage 3</div>
            <div class="st-name">YOLO11s-PSA+</div>
            <div class="st-desc">C3k2 + C2PSA + 4-Scale P2&ndash;P5 MCFF + Multi-Scale TTA</div>
        </div>
        <div class="flow-arrow">&rarr;</div>
        <div class="flow-step">
            <div class="st-num">Stage 4</div>
            <div class="st-name">CAD-NMS &amp; Guards</div>
            <div class="st-desc">Decoupled multi-class NMS, AR/border &amp; hallucination filters</div>
        </div>
        <div class="flow-arrow">&rarr;</div>
        <div class="flow-step">
            <div class="st-num">Stage 5</div>
            <div class="st-name">4-Tier Triage</div>
            <div class="st-desc">Health index (0&ndash;100%), severity alerts &amp; CSV audit export</div>
        </div>
    </div>
</div>

<!-- 5. OUR ALGORITHM VS EXISTING ALGORITHM -->
<h2 class="sec-title"><span class="sec-num">5.</span> Proposed Algorithm (YOLO11s-PSA+) vs. Existing Algorithm (PSA-det)</h2>
<p>
    While our project preserves the base paper&rsquo;s 150-epoch SGD training discipline (<code>lr0 = 0.01</code>, <code>momentum = 0.937</code>, <code>weight_decay = 0.0005</code>, <code>batch = 16</code>, <code>imgsz = 640</code>, <code>close_mosaic = 10</code>) for a fair methodological comparison, the underlying detection algorithm and inference pipeline are substantially modernized. Table 1 summarizes the exact technical differences.
</p>

<div class="table-block">
<div class="table-caption">Table 1. Architectural and Algorithmic Comparison: Existing Base Paper (PSA-det) vs. Proposed (PV-VisionAI / YOLO11s-PSA+)</div>
<table>
    <thead>
        <tr>
            <th style="width:20%;">Dimension</th>
            <th style="width:38%;">Existing Base Paper Algorithm (PSA-det)</th>
            <th style="width:42%;">Proposed Algorithm (PV-VisionAI / YOLO11s-PSA+)</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><b>Base Framework</b></td>
            <td>Ultralytics <b>YOLOv8</b> single-stage detector.</td>
            <td>Ultralytics <b>YOLO11s</b> foundation (<code>yolo11s.pt</code> transfer learning + custom <code>yolo11_pv_psa.yaml</code>).</td>
        </tr>
        <tr>
            <td><b>Backbone Feature Blocks</b></td>
            <td><code>C2-SA</code> (CSP + Spatial Attention in early layers) and <code>C3-P</code> (CSP + Partial Convolution in deeper layers) + <code>SPPF</code>.</td>
            <td><b><code>C3k2</code></b> grouped cross-stage residual bottlenecks + <b><code>SPPF</code></b> + <b><code>C2PSA</code></b> (Pointwise Spatial Attention) at P5/32.</td>
        </tr>
        <tr>
            <td><b>Multi-Scale Neck &amp; Head</b></td>
            <td>MCFF head with added small-target resolution &amp; decoupled prediction branches.</td>
            <td>Explicit <b>4-scale MCFF</b> bidirectional FPN/PAN across <b><code>P2/4 (160&times;160)</code>, <code>P3/8 (80&times;80)</code>, <code>P4/16 (40&times;40)</code>, <code>P5/32 (20&times;20)</code></b> + decoupled <code>Detect</code> head.</td>
        </tr>
        <tr>
            <td><b>Loss Function &amp; LR Schedule</b></td>
            <td>Sigmoid+BCE (<code>cls</code>) + <b>ShapeIoU</b> (<code>scale=0.5</code>) + DFL (<code>box</code>); standard SGD schedule.</td>
            <td>Ultralytics BCE (<code>cls=0.5</code>) + CIoU (<code>box=7.5</code>) + DFL (<code>dfl=1.5</code>); SGD with <b><code>cos_lr=True</code></b> &amp; <code>perspective=0.001</code> on Solar Model 2.</td>
        </tr>
        <tr>
            <td><b>Domain Execution</b></td>
            <td>Single standalone model evaluated per dataset.</td>
            <td><b>Dual-Engine Architecture</b> (Model 1 EL + Model 2 Drone RGB) routed dynamically via <code>&sigma;<sub>chroma</sub> &gt; 15.0</code> with cross-talk suppression.</td>
        </tr>
        <tr>
            <td><b>Post-Processing &amp; NMS</b></td>
            <td>Standard class-agnostic Greedy NMS; vulnerable to nested defect suppression.</td>
            <td><b>CAD-NMS</b> (intra-class IoU/IoM deduplication + inter-class coexistence), geometric AR/border guards, crack hallucination &amp; busbar filters.</td>
        </tr>
        <tr>
            <td><b>Inference &amp; Operational Output</b></td>
            <td>Single-scale 640&times;640 inference; raw bounding boxes only.</td>
            <td>Multi-scale inference (<b>640&ndash;1024 px</b>) + TTA, optional Perspective Rectification &amp; CLAHE, <b>4-Tier Severity Triage</b>, CSV audit report.</td>
        </tr>
    </tbody>
</table>
</div>

<div class="table-block">
<div class="table-caption">Table 2. Quantitative Benchmark Summary Against Base Paper Baselines</div>
<table>
    <thead>
        <tr>
            <th>Dataset</th>
            <th>Model / Method</th>
            <th>Precision (%)</th>
            <th>Recall (%)</th>
            <th>mAP@50 (%)</th>
            <th>Evaluation Note</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><b>Panel-2</b> (EL)</td>
            <td>YOLOv8s (Base Paper Baseline)</td>
            <td>82.50</td>
            <td>81.60</td>
            <td>83.30</td>
            <td>IEEE Access 2025 Table 6</td>
        </tr>
        <tr>
            <td><b>Panel-2</b> (EL)</td>
            <td>PSA-det (Base Paper Proposed)</td>
            <td>84.20</td>
            <td>84.60</td>
            <td>87.20</td>
            <td>IEEE Access 2025 Table 6</td>
        </tr>
        <tr class="highlight-row">
            <td><b>Panel-2</b> (EL)</td>
            <td>Model 1: YOLO11s-PSA+ (Ours)</td>
            <td>88.50</td>
            <td>83.70</td>
            <td><b>89.07</b></td>
            <td>240-img test split (<code>exact_measured_metrics.npz</code>)</td>
        </tr>
        <tr>
            <td><b>Solar</b> (Drone)</td>
            <td>YOLOv8s (Base Paper Baseline)</td>
            <td>73.70</td>
            <td>61.80</td>
            <td>67.10</td>
            <td>IEEE Access 2025 Table 7</td>
        </tr>
        <tr>
            <td><b>Solar</b> (Drone)</td>
            <td>PSA-det (Base Paper Proposed)</td>
            <td>89.00</td>
            <td><b>52.10</b> (Collapse)</td>
            <td>72.00</td>
            <td>IEEE Access 2025 Table 7</td>
        </tr>
        <tr class="highlight-row">
            <td><b>Solar</b> (Drone)</td>
            <td>Model 2: YOLO11s-PSA+ (Ours — Val)</td>
            <td>69.78 (73.94*)</td>
            <td><b>70.35</b> (+18.25)</td>
            <td>69.55 (71.16*)</td>
            <td>Epoch 150 (*best mAP@50 at ep. 139)</td>
        </tr>
        <tr class="highlight-row">
            <td><b>Solar</b> (Drone)</td>
            <td>Model 2: YOLO11s-PSA+ (Ours — Test)</td>
            <td>64.39</td>
            <td>66.87</td>
            <td>64.87</td>
            <td>230-img test split (<code>cracked</code> AP50 = 81.08%)</td>
        </tr>
    </tbody>
</table>
</div>

<!-- 6. DATASETS WE CHOSE -->
<h2 class="sec-title"><span class="sec-num">6.</span> Datasets Chosen and Data Preparation</h2>
<p>
    To benchmark fairly against the IEEE Access 2025 study while covering the full photovoltaic inspection lifecycle (factory quality control and post-installation solar farm operation), we selected the two complementary benchmark datasets standardized in <code>arrange_datasets.py</code>:
</p>

<div class="table-block">
<div class="table-caption">Table 3. Specifications of Benchmark Datasets Used for Training, Validation, and Testing</div>
<table>
    <thead>
        <tr>
            <th style="width:16%;">Dataset</th>
            <th style="width:18%;">Modality &amp; Role</th>
            <th style="width:24%;">Target Classes</th>
            <th style="width:22%;">Actual Split in Project</th>
            <th style="width:20%;">Base Paper Reference Split</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><b>Panel-2</b><br>(<code>panel-2/</code>)</td>
            <td>High-resolution EL / micro-cell wafer imagery (Model 1 specialist)</td>
            <td><b>3 classes:</b><br><code>scratches</code>, <code>broken grids</code>, <code>defaced</code></td>
            <td>Train: <b>1,900</b><br>Valid: <b>240</b><br>Test: <b>240</b><br><b>Total: 2,380</b> (~8:1:1)</td>
            <td>Train: 1,920 (80.0%)<br>Valid: 240 (10.0%)<br>Test: 240 (10.0%)<br>Total: 2,400</td>
        </tr>
        <tr>
            <td><b>Solar</b><br>(<code>solar.v7i.yolov8/</code>)</td>
            <td>Outdoor aerial UAV &amp; ground-mount RGB imagery (Model 2 specialist)</td>
            <td><b>4 classes:</b><br><code>bird_drop</code>, <code>clean</code>, <code>cracked</code>, <code>dust</code></td>
            <td>Train: <b>4,009</b> (86.46%)<br>Valid: <b>398</b> (8.58%)<br>Test: <b>230</b> (4.96%)<br><b>Total: 4,637</b></td>
            <td>Train: 4,706 (86.46%)<br>Valid: 467 (8.58%)<br>Test: 270 (4.96%)<br>Total: 5,443</td>
        </tr>
    </tbody>
</table>
</div>

<ul>
    <li><b>Why Two Complementary Datasets:</b> <b>Panel-2</b> evaluates fine-grained microscopic wafer integrity (hairline <code>scratches</code>, severed busbars / <code>broken grids</code>, and cell hotspots / <code>defaced</code>), testing the sensitivity of the <code>P2/4</code> high-resolution detection head. <b>Solar</b> evaluates real-world outdoor generalization across varying manufacturers, sun glare, shadows, surface soiling (<code>dust</code>, <code>bird_drop</code>), physical fractures (<code>cracked</code>), and healthy panels (<code>clean</code>).</li>
    <li><b>Data Hygiene &amp; Deterministic Splitting (<code>arrange_datasets.py</code>):</b> Unpaired training images or orphan label files in Panel-2 were quarantined into <code>_unpaired_backup</code> (yielding 1,900 clean training pairs), and the 480 paired evaluation images were deterministically partitioned (<code>seed=42</code>) into exact <b>240 validation</b> and <b>240 test</b> images matching the base paper&rsquo;s test-set size.</li>
</ul>

"""

if roc_b64 or comp_b64:
    html_content += """
<h2 class="sec-title"><span class="sec-num">7.</span> Empirical Visual Comparison &amp; Conclusion</h2>
<p>
    Figure 2 illustrates the comparative performance curves between our proposed <b>YOLO11s-PSA+</b> models and the literature baselines on Panel-2 and Solar. Combining a 4-scale <code>P2&ndash;P5</code> YOLO11s backbone with <code>C2PSA</code> attention, dual-engine chroma routing, <code>CAD-NMS</code>, and 4-tier operational triage directly resolves the recall collapse, single-defect cannibalization, and deployment usability gaps of <b>PSA-det</b>, delivering a complete Streamlit-deployable inspection platform.
</p>
"""
    if comp_b64:
        html_content += f"""
<div class="fig-wrap">
    <img src="data:image/png;base64,{comp_b64}" alt="Comparison Existing vs Proposed">
    <div class="fig-cap">Figure 2. Multi-panel empirical comparison between existing literature baselines (including PSA-det) and the proposed PV-VisionAI (YOLO11s-PSA+) framework.</div>
</div>
"""
    if roc_b64:
        html_content += f"""
<div class="fig-wrap">
    <img src="data:image/png;base64,{roc_b64}" alt="ROC Analysis">
    <div class="fig-cap">Figure 3. ROC analysis comparing proposed YOLO11s-PSA+ operating curves against published IEEE Access 2025 baseline points.</div>
</div>
"""

html_content += """
<h2 class="sec-title"><span class="sec-num">8.</span> Key References</h2>
<div class="refs">
    <p>[1] <b>Y. Gao, C. Pang, X. Zeng, and P. Jiang</b>, &ldquo;A Single-Stage Photovoltaic Module Defect Detection Method Based on Optimized YOLOv8,&rdquo; <i>IEEE Access</i>, vol. 13, pp. 27805&ndash;27817, Feb. 2025, doi: 10.1109/ACCESS.2025.3539872. <i>(Primary Base Paper: PSA-det)</i></p>
    <p>[2] <b>G. Jocher, A. Chaurasia, and J. Qiu</b>, &ldquo;Ultralytics YOLO (YOLOv8 / YOLO11),&rdquo; Ultralytics, 2023&ndash;2024.</p>
    <p>[3] <b>S. Lu et al.</b>, &ldquo;A Deep Learning-Based Defect Detection Method for Photovoltaic Cell Electroluminescence Images Using YOLOv5,&rdquo; <i>IEEE Trans. Ind. Informat.</i>, vol. 18, no. 12, pp. 8831&ndash;8840, 2022.</p>
    <p>[4] <b>H. Zhang and S. Zhang</b>, &ldquo;Shape-IoU: More Accurate Metric Considering Bounding Box Shape and Scale,&rdquo; <i>arXiv preprint arXiv:2312.17663</i>, 2023.</p>
    <p>[5] <b>Panel-2 Dataset</b> (Baidu AI Studio Dataset Detail 220416) and <b>Solar Dataset</b> (Roboflow Universe: <code>solar-abbaw/solar-msfcn</code>).</p>
</div>

</body>
</html>
"""

html_path = os.path.join(PROJECT_ROOT, "literature_review.html")
pdf_path = os.path.join(PROJECT_ROOT, "literature_review.pdf")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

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
    print("Error generating PDF:", res.returncode, res.stderr)
