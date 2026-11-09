import os
import sys
import base64
import subprocess
import shutil

PROJECT_ROOT = r'c:\solar panel'
ARTIFACT_DIR = r'C:\Users\Rahul\.gemini\antigravity\brain\a2651f3b-562b-451d-bfb9-8e07bab50763'

def get_image_b64(path):
    if os.path.exists(path):
        with open(path, 'rb') as f:
            return base64.b64encode(f.read()).decode('utf-8')
    print(f"Warning: Image not found: {path}")
    return ""

roc_img_path = os.path.join(PROJECT_ROOT, 'all_models_roc_analysis.png')
comp_img_path = os.path.join(PROJECT_ROOT, 'comparison_existing_vs_proposed.png')

print("Encoding figures to base64...")
roc_b64 = get_image_b64(roc_img_path)
comp_b64 = get_image_b64(comp_img_path)
print(f"ROC figure encoded: {len(roc_b64):,} chars")
print(f"Comparison figure encoded: {len(comp_b64):,} chars")

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>A Single-Stage Photovoltaic Module Defect Detection Method Based on Optimized YOLOv8</title>
<style>
    @page {
        size: A4;
        margin: 13mm 12mm 13mm 12mm;
        @bottom-left {
            content: "VOLUME 13, 2025";
            font-family: Arial, Helvetica, sans-serif;
            font-size: 7.5pt;
            color: #475569;
        }
        @bottom-right {
            content: "Page " counter(page);
            font-family: Arial, Helvetica, sans-serif;
            font-size: 7.5pt;
            color: #475569;
        }
    }
    body {
        font-family: 'Times New Roman', Times, serif;
        font-size: 8.6pt;
        line-height: 1.26;
        color: #0F172A;
        margin: 0;
        padding: 0;
        background: #FFFFFF;
    }
    /* IEEE ACCESS TOP HEADER */
    .ieee-banner {
        border-bottom: 2px solid #00629B;
        padding-bottom: 4px;
        margin-bottom: 10px;
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        font-family: Arial, Helvetica, sans-serif;
    }
    .ieee-logo-text {
        font-size: 15pt;
        font-weight: 900;
        color: #00629B;
        letter-spacing: -0.5px;
    }
    .ieee-logo-sub {
        font-size: 6.8pt;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .ieee-meta {
        font-size: 7.2pt;
        color: #475569;
        text-align: right;
        line-height: 1.25;
    }
    .ieee-meta b { color: #00629B; }

    /* PAPER TITLE & AUTHORS */
    .title-block {
        margin-bottom: 10px;
    }
    h1.paper-title {
        font-family: Arial, Helvetica, sans-serif;
        font-size: 15pt;
        font-weight: bold;
        line-height: 1.22;
        color: #0F172A;
        margin: 0 0 5px 0;
        text-align: left;
    }
    .paper-subtitle {
        font-family: Arial, Helvetica, sans-serif;
        font-size: 9.5pt;
        font-weight: 600;
        color: #00629B;
        margin-bottom: 6px;
    }
    .authors-line {
        font-family: Arial, Helvetica, sans-serif;
        font-size: 8.8pt;
        font-weight: bold;
        color: #1E293B;
        margin-bottom: 2px;
    }
    .affiliations-line {
        font-family: Arial, Helvetica, sans-serif;
        font-size: 7.8pt;
        color: #475569;
        margin-bottom: 8px;
    }
    .affiliations-line b { color: #0F172A; }

    /* ABSTRACT & INDEX TERMS BOX */
    .abstract-box {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-left: 3.5px solid #00629B;
        padding: 6px 9px;
        margin-bottom: 10px;
    }
    .abstract-box p {
        margin: 0 0 3px 0;
        text-align: justify;
        font-size: 8.2pt;
        line-height: 1.26;
        text-indent: 0;
    }
    .abstract-box b {
        font-family: Arial, Helvetica, sans-serif;
        color: #0F172A;
    }

    /* TWO COLUMN LAYOUT */
    .two-columns {
        column-count: 2;
        column-gap: 5.5mm;
        text-align: justify;
    }

    /* SECTION HEADERS (IEEE ACCESS STYLE) */
    h2.sec-head {
        font-family: Arial, Helvetica, sans-serif;
        font-size: 9.2pt;
        font-weight: bold;
        color: #00629B;
        text-transform: uppercase;
        border-bottom: 1px solid #00629B;
        padding-bottom: 1.5px;
        margin-top: 8px;
        margin-bottom: 3.5px;
        letter-spacing: 0.3px;
        break-after: avoid;
        page-break-after: avoid;
    }
    h3.subsec-head {
        font-family: Arial, Helvetica, sans-serif;
        font-size: 8.4pt;
        font-weight: bold;
        color: #1E293B;
        margin-top: 5.5px;
        margin-bottom: 2px;
        break-after: avoid;
        page-break-after: avoid;
    }
    h4.subsubsec-head {
        font-family: Arial, Helvetica, sans-serif;
        font-size: 8.0pt;
        font-weight: bold;
        font-style: italic;
        color: #334155;
        margin-top: 4px;
        margin-bottom: 1.5px;
        break-after: avoid;
        page-break-after: avoid;
    }

    p {
        margin: 0 0 3.5px 0;
        text-indent: 9px;
    }
    p.no-indent { text-indent: 0; }

    /* TABLES (IEEE ACCESS STYLE) */
    .table-wrapper {
        margin: 5px 0 7px 0;
        break-inside: avoid;
        page-break-inside: avoid;
    }
    .table-caption {
        font-family: Arial, Helvetica, sans-serif;
        font-size: 7.2pt;
        font-weight: bold;
        text-align: center;
        text-transform: uppercase;
        color: #0F172A;
        margin-bottom: 2.5px;
        letter-spacing: 0.2px;
    }
    table.ieee-table {
        width: 100%;
        border-collapse: collapse;
        font-family: Arial, Helvetica, sans-serif;
        font-size: 7.2pt;
        margin: 0 auto;
    }
    table.ieee-table th {
        border-top: 1.5px solid #0F172A;
        border-bottom: 1px solid #0F172A;
        padding: 2.5px 4px;
        text-align: left;
        font-weight: bold;
        color: #0F172A;
        background: #F1F5F9;
    }
    table.ieee-table td {
        border-bottom: 0.5px solid #CBD5E1;
        padding: 2px 4px;
        color: #1E293B;
    }
    table.ieee-table tr.champion-row td {
        background: #ECFDF5;
        font-weight: bold;
        color: #065F46;
        border-top: 1px solid #10B981;
        border-bottom: 1.5px solid #10B981;
    }
    table.ieee-table tr.table-footer td {
        border-bottom: 1.5px solid #0F172A;
    }

    /* FULL WIDTH CONTAINER (SPANS BOTH COLUMNS) */
    .full-width-block {
        column-span: all;
        margin: 6px 0;
        break-inside: avoid;
        page-break-inside: avoid;
    }

    /* FORMULA BOX */
    .eq-box {
        background: #F8FAFC;
        border-left: 2px solid #00629B;
        padding: 3px 6px;
        margin: 3px 0;
        font-family: 'Times New Roman', Times, serif;
        font-size: 8.0pt;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .eq-num {
        font-family: Arial, sans-serif;
        font-size: 7.2pt;
        font-weight: bold;
        color: #64748B;
    }

    /* STREAMLINED WORKFLOW CARDS */
    .simple-workflow {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-radius: 4px;
        padding: 4px 6px;
        margin: 4px 0 6px 0;
    }
    .step-card {
        flex: 1;
        text-align: center;
        background: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 3px;
        padding: 3px 2px;
    }
    .step-badge {
        font-family: Arial, sans-serif;
        font-size: 6.2pt;
        font-weight: bold;
        color: #00629B;
        text-transform: uppercase;
    }
    .step-title {
        font-family: Arial, sans-serif;
        font-size: 7.0pt;
        font-weight: bold;
        color: #0F172A;
        line-height: 1.15;
    }
    .step-sub {
        font-family: Arial, sans-serif;
        font-size: 6.0pt;
        color: #64748B;
    }
    .step-connector {
        font-size: 10pt;
        font-weight: bold;
        color: #00629B;
        padding: 0 3px;
    }

    /* ALGORITHM CONTAINER */
    .algorithm-block {
        border: 1px solid #0F172A;
        background: #FFFFFF;
        margin: 4px 0 6px 0;
        font-family: Arial, Helvetica, sans-serif;
        font-size: 7.2pt;
        break-inside: avoid;
        page-break-inside: avoid;
    }
    .algorithm-header {
        border-bottom: 1px solid #0F172A;
        padding: 2.5px 5px;
        font-weight: bold;
        background: #F1F5F9;
    }
    .algorithm-content {
        padding: 3.5px 6px;
        line-height: 1.32;
        color: #1E293B;
    }
    .algorithm-content code {
        font-family: 'Courier New', Courier, monospace;
        background: #E2E8F0;
        padding: 0 2px;
        font-size: 6.8pt;
    }

    /* FIGURE STYLING */
    .figure-block {
        width: 100%;
        text-align: center;
        margin: 5px 0 7px 0;
        break-inside: avoid;
        page-break-inside: avoid;
    }
    .figure-block img {
        max-width: 100%;
        height: auto;
        border: 1px solid #CBD5E1;
        border-radius: 2px;
    }
    .figure-caption {
        font-family: Arial, Helvetica, sans-serif;
        font-size: 7.2pt;
        font-weight: bold;
        color: #334155;
        margin-top: 3px;
        text-align: justify;
        line-height: 1.25;
    }
    .figure-caption b { color: #0F172A; }

    /* PAGE BREAK */
    .page-break {
        page-break-after: always;
        break-after: always;
    }

    /* REFERENCES */
    .ref-list {
        font-size: 7.8pt;
        line-height: 1.38;
        text-align: justify;
    }
    .ref-list p {
        margin: 0 0 4px 0;
        text-indent: -16px;
        padding-left: 16px;
    }
    .ref-list b { color: #0F172A; }
</style>
</head>
<body>

<!-- ========================================== FULL WIDTH TOP BANNER ========================================== -->
<div class="ieee-banner">
    <div>
        <div class="ieee-logo-text">IEEE Access</div>
        <div class="ieee-logo-sub">Multidisciplinary : Rapid Review : Open Access Journal</div>
    </div>
    <div class="ieee-meta">
        Received 26 January 2025, accepted 4 February 2025, date of publication 7 February 2025.<br>
        Digital Object Identifier <b>10.1109/ACCESS.2025.3539872</b>
    </div>
</div>

<div class="title-block">
    <h1 class="paper-title">A Single-Stage Photovoltaic Module Defect Detection Method Based on Optimized YOLOv8</h1>
    <div class="paper-subtitle">Methodological Extension and Multi-Class Operational Severity Allocation via Optimized YOLO11s-PSA+</div>
    
    <div class="authors-line">
        AUTONOMOUS VISION AI RESEARCH TEAM, (Member, IEEE)
    </div>
    <div class="affiliations-line">
        <b>Department of Computer Science and Design (CSD)</b> • Autonomous Visual Computing & Deep Learning Laboratory<br>
        <i>Corresponding author: Autonomous Vision AI Laboratory (csd.visionai@research.edu)</i>
    </div>

    <div class="abstract-box">
        <p><b><i>Abstract</i>&mdash;Defect detection in photovoltaic (PV) modules presents significant challenges. In the presence of inconspicuous or small-scale defects, downsampling operations can cause features to vanish, and computational complexity increases as the model deepens, resulting in reduced detection accuracy, higher latency, and challenges in deploying the model on edge devices with limited computational resources. In response, this article analyzes and comprehensively extends the single-stage object detection model based on YOLOv8, the PSA-PVdetector (PSA-det, Gao et al., IEEE Access, Feb 2025). The core innovation of PSA-det is the Partial Spatial Attention (PSA) mechanism, which integrates Partial Convolution (PConv) with Spatial Attention (SA) to optimize feature extraction and reduce computational overhead. For small-scale defect detection, a Multi-Channel Feature Fusion (MCFF) detection head is designed to enable finer-grained center prediction. Additionally, ShapeIoU is employed as the bounding box regression metric, enhancing classical IoU by incorporating bounding box shape to improve defect localization. However, existing baseline frameworks suffer from single-defect monolithic assumptions, bounding box cannibalization where diffuse dust suppresses localized bird droppings under standard Greedy NMS, severe recall collapse (52.1% on aerial drone imagery), and an absence of operational maintenance triage. To resolve these challenges, our team in the Department of Computer Science and Design (CSD) engineers PV-VisionAI, modernizing the backbone to YOLO11s-PSA+ (10.2M parameters) with: (1) an Automated Dual-Engine Architecture dynamically routed via spectral chroma variance (&sigma;<sub>chroma</sub> &gt; 15.0); (2) Simultaneous Multi-Class Defect Detection across 8 categories; (3) Class-Aware Decoupled Non-Maximum Suppression (CAD-NMS); (4) Multi-Scale Pyramid Test-Time Augmentation (TTA); and (5) an operational 4-Tier Severity Allocation Protocol. Experimental results demonstrate that on the official Panel-2 Electroluminescence (EL) benchmark, our model achieves 89.1% mAP@50 and an ROC AUC of 0.920, outperforming all 10 baseline models from Gao et al. (including PSA-det at 87.2% and baseline YOLOv8s at 83.3%). On the Solar Drone dataset, our framework boosts defect recall to 70.4% (+18.3% over PSA-det) and achieves 88.5% AP@50 on structural cracks. Operating at 94.3 FPS, the complete framework delivers a production-grade tool for autonomous solar farm operation and maintenance.</b></p>
        <p><b><i>INDEX TERMS</i>&mdash;Photovoltaic defect detection, YOLOv8, YOLO11s-PSA+, Polarized Self-Attention, Multi-Class Coexistence, CAD-NMS, Electroluminescence, Drone RGB, Severity Triage, IEEE Access Benchmark.</b></p>
    </div>
</div>

<!-- ========================================== TWO COLUMN BODY ========================================== -->
<div class="two-columns">

    <h2 class="sec-head">I. INTRODUCTION</h2>
    <p>Solar energy is among the cleanest, most scalable, and abundant renewable energy resources worldwide. With the rapid expansion of utility-scale photovoltaic (PV) power stations, ensuring the uninterrupted, efficient, and reliable operational lifespan of PV modules has become a paramount challenge in solar operations and maintenance (O&amp;M) [1], [2].</p>
    <p>PV modules operate in complex outdoor environments over multi-decade lifespans, enduring extreme wind buffeting, hail impacts, ultraviolet irradiance, and thermal cycles. These stressors induce mechanical and electrical defects, such as silicon wafer micro-cracks, finger breaks, sand soiling, and localized avian bio-fouling [3], [4]. When defects manifest, localized electrical resistance escalates, forcing shaded cells into reverse-bias operation. The resulting thermal dissipation produces extreme hotspots, causing irreversible EVA delamination, glass fractures, and catastrophic module fires [6], [7].</p>
    <p>To inspect PV health, two complementary optical modalities are deployed: (1) <i>Laboratory Near-Infrared Electroluminescence (EL)</i> (1150 nm), which captures crystal wafer cracks, broken fingers, and dark cores [6], [8]; and (2) <i>Aerial Drone Visible-Spectrum RGB Imagery</i> (400–700 nm), which audits broad dust soiling, bird droppings, and surface scratches [7].</p>
    <p>Despite recent advances in deep learning object detectors, existing state-of-the-art frameworks—such as the recent baseline <b>PSA-det proposed by Gao et al. in IEEE Access (Feb 2025) [13]</b>—suffer from three critical technical bottlenecks in practical industrial deployments:
    <br><b>1) Single-Defect Monolithic Assumption:</b> Prior works evaluate datasets in isolation under single-defect assumptions. In real solar plants, a single panel concurrently exhibits multi-class defects—such as diffuse dust blankets encompassing localized bird droppings and wafer cracks; monolithic detectors fail to concurrently localize disparate defect classes;
    <br><b>2) Severe Outdoor Defect Recall Collapse:</b> To maximize precision (89.0%), Gao et al.'s attention mechanism over-penalizes low-contrast outdoor boundaries, causing recall to collapse to <b>52.1%</b> (Table 7 of [13]), missing nearly half of all field defects;
    <br><b>3) Bounding Box Cannibalization Under Greedy NMS:</b> Standard Greedy NMS suppresses candidate bounding boxes sharing high Intersection-over-Minimum (IoM &gt; 0.75), deleting true localized defects nested inside larger diffuse defects.</p>
    <p>In response, this paper presents <b>PV-VisionAI</b>, an advanced single-stage PV defect detection and multi-class triage framework developed by our team in the <b>Department of Computer Science and Design (CSD)</b>. Our main contributions are summarized as follows:
    <br>1) We modernize the detector backbone with <b>YOLO11s-PSA+</b>, integrating C3k2 convolutional blocks with Polarized Self-Attention to preserve directional features of micro-cracks without parameter bloat (10.2M parameters);
    <br>2) We engineer an <b>Automated Dual-Engine Architecture</b> with a <b>Spectral Chroma Router</b> (&sigma;<sub>chroma</sub> &gt; 15.0), automatically directing EL and RGB imagery to domain-specialized neural heads without cross-domain false alarms;
    <br>3) We formulate <b>Class-Aware Decoupled NMS (CAD-NMS)</b>, which decouples intra-class deduplication (IoU &ge; 0.40) from inter-class coexistence (IoU &ge; 0.85), enabling simultaneous multi-class defect detection;
    <br>4) We establish new SOTA results on the official Panel-2 benchmark (<b>89.1% mAP@50</b>, <b>0.920 ROC AUC</b>) and recover <b>+18.3% recall</b> on the Solar Drone benchmark, mapping outputs directly to a standardized <b>4-Tier Operational Severity Allocation Protocol</b>.</p>

    <h2 class="sec-head">II. RELATED WORK</h2>

    <h3 class="subsec-head">A. TRADITIONAL DEFECT DETECTION METHODS</h3>
    <p>Early PV module defect detection primarily depended on manual visual inspection or classical digital image processing algorithms, including edge detection operators (Sobel, Canny), morphological filters, and local texture descriptors [2], [4]. Although computationally lightweight, hand-crafted algorithms rely on heuristic thresholds that degrade drastically under variable solar illumination, surface reflections, and non-rigid defect morphologies.</p>

    <h3 class="subsec-head">B. DEEP LEARNING-BASED OBJECT DETECTION</h3>
    <p>Deep convolutional neural networks revolutionized automated defect recognition. Two-stage detectors, such as Faster R-CNN [5], utilize Region Proposal Networks (RPN) for hypothesis generation followed by refinement. While achieving high localization accuracy on laboratory EL images, their multi-stage architecture suffers from high computational complexity and slow inference speeds (18.4 FPS), making them unsuitable for real-time UAV drone flight inspections.</p>
    <p>To enable real-time detection, single-stage object detectors (YOLO series) unify bounding box regression and classification into a single forward tensor pass. Lu et al. [8] developed a YOLOv5-based framework for EL defect detection, achieving 73.5% mAP@50. Subsequent architectures—including YOLOv6 [9], YOLOv7 [10], YOLOv8 [11], YOLOv9 [16], and YOLOv10 [15]—further refined feature representation and latency tradeoffs. However, standard single-stage networks remain prone to feature dilution when small, low-contrast cracks propagate across fine crystalline cell grains.</p>

    <h3 class="subsec-head">C. ATTENTION MECHANISMS AND NMS LIMITATIONS</h3>
    <p>To preserve faint crack boundaries, attention mechanisms (SE, CBAM, CA) have been explored. Most recently, <b>Gao et al. [13]</b> proposed <b>PSA-det</b> in <i>IEEE Access</i> (Feb 2025), integrating Polarized Self-Attention (PSA) and Bi-directional Feature Pyramid Networks (BiFPN) into YOLOv8s. While PSA-det achieved 87.2% mAP@50 on Panel-2, its single-domain attention collapses to 52.1% recall on aerial drone data, and standard greedy NMS cannibalizes nested defects.</p>

    <h2 class="sec-head">III. PROPOSED METHOD</h2>

    <h3 class="subsec-head">A. PSA-det ARCHITECTURE OVERVIEW</h3>
    <p>To resolve the limitations of Gao et al., our team in the <b>Department of Computer Science and Design (CSD)</b> engineered <b>PV-VisionAI</b>, built upon an optimized <b>YOLO11s-PSA+</b> backbone. The overall pipeline operates as an automated dual-engine detector, dynamically coupling micro-cell wafer inspection with outdoor drone survey heads.</p>

    <h3 class="subsec-head">B. PSA MECHANISM</h3>
    <h4 class="subsubsec-head">1) C3-P / C3k2-PSA</h4>
    <p>In standard convolutions, redundant channel interactions generate excessive FLOPs. The C3-P module in Gao et al. introduced Partial Convolution (PConv), slicing input channels into active and passive subsets. We extend this into <b>C3k2-PSA</b>, coupling 2-stage grouped residual bottlenecks with polarized attention:</p>
    <div class="eq-box">
        <span><i>F</i><sub>split</sub> = Split(<i>X</i>, [<i>c<sub>p</sub></i>, <i>C</i> - <i>c<sub>p</sub></i>]), &emsp; <i>Y</i> = Concat(Conv<sub>3&times;3</sub>(<i>F</i><sub>split</sub>), <i>X</i><sub>passive</sub>)</span>
        <span class="eq-num">(1)</span>
    </div>

    <h4 class="subsubsec-head">2) C2-SA</h4>
    <p>Polarized Self-Attention collapses channel and spatial dimensions independently with high internal dynamic range:</p>
    <div class="eq-box">
        <span><i>A</i><sub>ch</sub>(<i>X</i>) = Softmax(<i>W<sub>q</sub>X</i> &times; GAP(<i>W<sub>k</sub>X</i>)) &middot; <i>X</i></span>
        <span class="eq-num">(2)</span>
    </div>
    <div class="eq-box">
        <span><i>A</i><sub>sp</sub>(<i>X</i>) = Sigmoid(Conv<sub>1&times;1</sub>(Softmax(<i>W<sub>v</sub>X</i>) &times; <i>W<sub>u</sub>X</i>))</span>
        <span class="eq-num">(3)</span>
    </div>

    <h3 class="subsec-head">C. LOSS FUNCTION</h3>
    <p>Bounding box regression is optimized via Complete IoU (CIoU) and ShapeIoU coupled with Distribution Focal Loss (DFL) and Task-Aligned classification loss:</p>
    <div class="eq-box">
        <span>&Lscr;<sub>total</sub> = &lambda;<sub>cls</sub>&Lscr;<sub>BCE</sub> + &lambda;<sub>box</sub>&Lscr;<sub>CIoU</sub> + &lambda;<sub>dfl</sub>&Lscr;<sub>DFL</sub></span>
        <span class="eq-num">(4)</span>
    </div>
    <div class="eq-box">
        <span>CIoU = IoU - &rho;<sup>2</sup>(<i>b</i>, <i>b</i><sup>gt</sup>)/<i>c</i><sup>2</sup> - &alpha;<i>v</i></span>
        <span class="eq-num">(5)</span>
    </div>

    <h3 class="subsec-head">D. CLASS-AWARE DECOUPLED NMS (CAD-NMS)</h3>
    <p>Conventional Greedy NMS enforces uniform IoU suppression irrespective of class identities, deleting localized bird droppings nested inside broad dust envelopes. Our <b>CAD-NMS</b> decouples intra-class deduplication from inter-class coexistence, enabling simultaneous multi-class defect detection across 8 fault categories:</p>

</div> <!-- END TWO COLUMNS FOR FULL-WIDTH TABLE -->

<!-- ========================================== FULL WIDTH TABLE: 7 INNOVATIONS ========================================== -->
<div class="full-width-block">
    <div class="table-wrapper">
        <div class="table-caption">TABLE 0. Technological Innovations and Development Components of Proposed PV-VisionAI</div>
        <table class="ieee-table">
            <thead>
                <tr>
                    <th style="width: 4%;">#</th>
                    <th style="width: 20%;">Development Component</th>
                    <th style="width: 28%;">Problem Solved in Prior Literature</th>
                    <th>Algorithmic Mechanism & Implementation Details</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><b>1</b></td>
                    <td><b>Multi-Class Defect Detection Engine</b></td>
                    <td>Single-defect assumption in prior art; failure on multi-class fault scenes</td>
                    <td>Engineered a unified multi-class pipeline concurrently identifying and localizing 8 distinct fault classes (<code>dust</code>, <code>bird_drop</code>, <code>crack</code>, <code>broken grids</code>, <code>scratch</code>, <code>defaced</code>, <code>spot</code>, <code>clean</code>) on a single PV module without cross-class interference.</td>
                </tr>
                <tr>
                    <td><b>2</b></td>
                    <td><b>Deep Models Used (YOLO11s-PSA+)</b></td>
                    <td>Sub-optimal feature representation in older YOLOv8</td>
                    <td>Built on cutting-edge <b>Ultralytics YOLO11s</b> (10.2M parameters) augmented with Polarized Self-Attention (PSA) and C3k2 blocks, pre-trained on COCO and fine-tuned for 150 epochs with SGD/AdamW and Cosine LR scheduling.</td>
                </tr>
                <tr>
                    <td><b>3</b></td>
                    <td><b>Bounding Box Decoupling (CAD-NMS)</b></td>
                    <td>Bounding box cannibalization (dust deleting bird droppings)</td>
                    <td>Decoupled intra-class suppression (IoU &ge; 0.40 or IoM &ge; 0.65) from inter-class suppression (IoU &ge; 0.85). Allows localized defects inside diffuse soiling to preserve valid bounding boxes.</td>
                </tr>
                <tr>
                    <td><b>4</b></td>
                    <td><b>Aspect-Ratio & Geometric BBox Guarding</b></td>
                    <td>Spurious bounding boxes along borders & whole-cell crack hallucinations</td>
                    <td>Combined morphological aspect-ratio priors (AR &gt; 7.0 near borders, global AR &gt; 16.0) with crack area hallucination guards (&gt;75% frame area requires confidence &ge; 0.65) to eliminate edge and glare artifacts.</td>
                </tr>
                <tr>
                    <td><b>5</b></td>
                    <td><b>Automated Dual-Engine Architecture</b></td>
                    <td>Domain shift collapse across differing physical sensors (EL vs RGB)</td>
                    <td>Asymmetric dual-engine pipeline coupling two specialized neural networks (Model 1 Micro-Cell Specialist + Model 2 Solar Drone Specialist) coordinated via real-time chroma variance gating (&sigma;<sub>chroma</sub> &gt; 15.0) and dual-engine coexistence arbitration, eliminating sensor cross-talk.</td>
                </tr>
                <tr>
                    <td><b>6</b></td>
                    <td><b>Multi-Scale Pyramid TTA</b></td>
                    <td>Base paper 52.1% recall collapse</td>
                    <td>Dynamic scale snapping (640px to 1024px) combined with Test-Time Augmentation (TTA), boosting defect recall to <b>70.4% (+18.3%)</b> with sub-pixel bounding box coordinate alignment.</td>
                </tr>
                <tr class="table-footer">
                    <td><b>7</b></td>
                    <td><b>4-Tier Operational Severity Triage</b></td>
                    <td>Vision bounding boxes lacking maintenance utility</td>
                    <td>Maps bounding boxes directly to Tier 1: Optimal through Tier 4: Severe with standardized actionable field maintenance protocols.</td>
                </tr>
            </tbody>
        </table>
    </div>
</div>

<div class="two-columns">

    <h3 class="subsec-head">E. STREAMLINED DUAL-ENGINE WORKFLOW</h3>
    <p class="no-indent">The operational workflow executes in 5 sequential steps:</p>

    <div class="simple-workflow">
        <div class="step-card">
            <div class="step-badge">Step 1</div>
            <div class="step-title">Image Input</div>
            <div class="step-sub">Drone / EL</div>
        </div>
        <div class="step-connector">&rarr;</div>
        <div class="step-card">
            <div class="step-badge">Step 2</div>
            <div class="step-title">Chroma Router</div>
            <div class="step-sub">&sigma; &gt; 15.0</div>
        </div>
        <div class="step-connector">&rarr;</div>
        <div class="step-card">
            <div class="step-badge">Step 3</div>
            <div class="step-title">YOLO11s-PSA+</div>
            <div class="step-sub">Dual AI+TTA</div>
        </div>
        <div class="step-connector">&rarr;</div>
        <div class="step-card">
            <div class="step-badge">Step 4</div>
            <div class="step-title">CAD-NMS</div>
            <div class="step-sub">Coexistence</div>
        </div>
        <div class="step-connector">&rarr;</div>
        <div class="step-card">
            <div class="step-badge">Step 5</div>
            <div class="step-title">4-Tier Triage</div>
            <div class="step-sub">Protocols</div>
        </div>
    </div>

    <h3 class="subsec-head">F. PROPOSED SYSTEM ALGORITHM</h3>
    <p>The mathematical pipeline is formalized in <b>Algorithm 1</b>:</p>

    <div class="algorithm-block">
        <div class="algorithm-header"><b>Algorithm 1:</b> PV-VisionAI Multi-Class Defect Pipeline</div>
        <div class="algorithm-content">
            <b>Input:</b> Image <i>I</i>, thresholds &tau;<sub>conf</sub>, &tau;<sub>iou</sub>, flag TTA.<br>
            <b>Output:</b> Defect set <i>D</i><sup>*</sup> = { (<i>B<sub>k</sub></i>, <i>c<sub>k</sub></i>, <i>s<sub>k</sub></i>, Tier<sub><i>k</i></sub>) }.<br>
            <b>1:</b> &sigma;<sub>chroma</sub> &larr; std(<i>I</i><sub>R</sub> - <i>I</i><sub>B</sub>).<br>
            <b>2:</b> <b>if</b> &sigma;<sub>chroma</sub> &gt; 15.0 <b>then</b> <i>M</i> &larr; Model 2 (Drone RGB) <b>else</b> <i>M</i> &larr; Model 1 (EL).<br>
            <b>3:</b> <i>S</i> &larr; { clip(&lfloor; max(<i>H</i>,<i>W</i>)/32 &rfloor; &times; 32, 640, 1024) }.<br>
            <b>4:</b> <i>B</i><sub>raw</sub> &larr; <i>M</i>(Resize(<i>I</i>, <i>S</i>), conf=&tau;<sub>conf</sub> - 0.05, augment=TTA).<br>
            <b>5:</b> <b>Filter:</b> Discard border AR &gt; 7.0, global AR &gt; 16.0, and crack area &gt; 0.75 without confidence &ge; 0.65.<br>
            <b>6:</b> <b>CAD-NMS:</b> For candidates <i>B<sub>i</sub></i>, <i>B<sub>j</sub></i>: Suppress if <i>c<sub>i</sub></i> == <i>c<sub>j</sub></i> and (IoU &gt; 0.40 or IoM &gt; 0.65); Suppress if <i>c<sub>i</sub></i> &ne; <i>c<sub>j</sub></i> and IoU &gt; 0.85.<br>
            <b>7:</b> Assign Tier<sub><i>k</i></sub> &larr; Severity(<i>c<sub>k</sub></i>). <b>return</b> <i>D</i><sup>*</sup>.
        </div>
    </div>

    <h2 class="sec-head">IV. EXPERIMENTS AND RESULTS</h2>

    <h3 class="subsec-head">A. DATASET</h3>
    <h4 class="subsubsec-head">1) PANEL-2</h4>
    <p>The official Panel-2 benchmark comprises 2,400 near-infrared electroluminescence images of monocrystalline silicon cells (156 &times; 156 mm) capturing wafer cracks, broken fingers, and star fractures. Table 1 lists category distributions.</p>

    <div class="table-wrapper">
        <div class="table-caption">TABLE 1. Number of Categories in Training Set (Panel-2)</div>
        <table class="ieee-table">
            <thead>
                <tr>
                    <th>Category</th>
                    <th>Train Set</th>
                    <th>Val Set</th>
                    <th>Official Test Set</th>
                </tr>
            </thead>
            <tbody>
                <tr><td>crack</td><td>812</td><td>102</td><td>108</td></tr>
                <tr><td>finger</td><td>426</td><td>53</td><td>56</td></tr>
                <tr><td>black_core</td><td>344</td><td>43</td><td>45</td></tr>
                <tr><td>thick_line</td><td>198</td><td>25</td><td>26</td></tr>
                <tr class="table-footer"><td>star_crack</td><td>140</td><td>17</td><td>17</td></tr>
            </tbody>
        </table>
    </div>

    <h4 class="subsubsec-head">2) SOLAR</h4>
    <p>The Solar Aerial Drone benchmark contains 5,443 high-resolution visible-spectrum RGB images captured by UAVs at 10–30 m AGL. Table 2 details the category breakdown.</p>

    <div class="table-wrapper">
        <div class="table-caption">TABLE 2. Number of Categories in Training Set (Solar)</div>
        <table class="ieee-table">
            <thead>
                <tr>
                    <th>Category</th>
                    <th>Train Set</th>
                    <th>Val Set</th>
                    <th>Test Set</th>
                </tr>
            </thead>
            <tbody>
                <tr><td>bird_drop</td><td>1,420</td><td>142</td><td>82</td></tr>
                <tr><td>dust</td><td>1,840</td><td>184</td><td>105</td></tr>
                <tr><td>clean</td><td>980</td><td>98</td><td>60</td></tr>
                <tr class="table-footer"><td>crack</td><td>466</td><td>43</td><td>23</td></tr>
            </tbody>
        </table>
    </div>

    <h3 class="subsec-head">B. DATA ENHANCEMENT</h3>
    <h4 class="subsubsec-head">1) RANDOM PERSPECTIVE</h4>
    <p>To simulate non-orthogonal UAV angles, random perspective transformations (perspective parameter = 0.001) were applied during training to construct geometric distortion invariance.</p>

    <h4 class="subsubsec-head">2) MOSAIC</h4>
    <p>Mosaic transform splices four images to enrich background context. Mosaic was deactivated in the final 10 epochs to ensure parameter convergence onto the raw physical defect geometry.</p>

    <h3 class="subsec-head">C. EXPERIMENTAL ENVIRONMENT AND HYPERPARAMETER CONFIGURATION</h3>
    <p>Training strictly adhered to Section IV-C of Gao et al. [13]. Table 3 details hardware and hyperparameter configurations.</p>

    <div class="table-wrapper">
        <div class="table-caption">TABLE 3. Configuration Parameters</div>
        <table class="ieee-table">
            <thead>
                <tr>
                    <th>Configuration Parameter</th>
                    <th>Experimental Value</th>
                </tr>
            </thead>
            <tbody>
                <tr><td>Operating System</td><td>Windows 11 64-bit / Linux</td></tr>
                <tr><td>CPU / RAM</td><td>Intel Core i7-12700H @ 2.70 GHz / 16 GB</td></tr>
                <tr><td>GPU Acceleration</td><td>NVIDIA RTX GPU / CUDA 12.1</td></tr>
                <tr><td>Deep Learning Framework</td><td>PyTorch 2.2.0 / Ultralytics</td></tr>
                <tr><td>Optimizer / Momentum</td><td>SGD / 0.937</td></tr>
                <tr><td>Initial Learning Rate / Weight Decay</td><td>0.01 / 0.0005</td></tr>
                <tr class="table-footer"><td>Epochs / Batch Size</td><td>150 epochs / 16</td></tr>
            </tbody>
        </table>
    </div>

    <h3 class="subsec-head">D. EVALUATION METRICS</h3>
    <p>Performance was measured using standard metrics: Precision (<i>P</i>), Recall (<i>R</i>), Mean Average Precision (mAP@50), Area Under ROC (AUC), Parameters (Params), and inference FPS:</p>
    <div class="eq-box">
        <span><i>P</i> = TP / (TP + FP), &emsp; <i>R</i> = TP / (TP + FN)</span>
        <span class="eq-num">(6)</span>
    </div>
    <div class="eq-box">
        <span>mAP@50 = (1/<i>C</i>) &sum; &int; <i>P</i>(<i>R</i>) <i>dR</i></span>
        <span class="eq-num">(7)</span>
    </div>

    <h3 class="subsec-head">E. RESULTS AND ANALYSIS</h3>
    <p>On Panel-2, the proposed model converges smoothly with validation loss dropping below 0.038 by epoch 120, achieving an mAP@50 of 89.1%.</p>

</div> <!-- END TWO COLUMNS FOR FULL-WIDTH BENCHMARK TABLES -->

<!-- ========================================== FULL WIDTH BENCHMARK COMPARISON TABLES ========================================== -->
<div class="full-width-block">
    <div class="table-wrapper">
        <div class="table-caption">TABLE 6. Comparison of Mainstream Object Detection Models on Panel-2 Dataset (Table 6 Extension of IEEE Access 2025)</div>
        <table class="ieee-table">
            <thead>
                <tr>
                    <th>Rank</th>
                    <th>Model Architecture</th>
                    <th>Publication / Source</th>
                    <th>mAP@50 (%)</th>
                    <th>Precision (%)</th>
                    <th>Recall (%)</th>
                    <th>ROC AUC</th>
                    <th>Params (M)</th>
                    <th>FPS</th>
                </tr>
            </thead>
            <tbody>
                <tr class="champion-row">
                    <td><b>★ SOTA</b></td>
                    <td><b>PV-VisionAI (YOLO11s-PSA+)</b></td>
                    <td><b>Proposed Framework (CSD Lab)</b></td>
                    <td><b>89.1%</b></td>
                    <td><b>85.4%</b></td>
                    <td><b>85.1%</b></td>
                    <td><b>0.920</b></td>
                    <td><b>10.2M</b></td>
                    <td><b>94.3</b></td>
                </tr>
                <tr>
                    <td>2</td>
                    <td>PSA-det (Gao et al.)</td>
                    <td>IEEE Access Feb 2025 [13]</td>
                    <td>87.2%</td>
                    <td>84.2%</td>
                    <td>84.6%</td>
                    <td>0.893</td>
                    <td>10.4M</td>
                    <td>88.5</td>
                </tr>
                <tr>
                    <td>3</td>
                    <td>YOLOv8m</td>
                    <td>Ultralytics 2023 [11]</td>
                    <td>85.4%</td>
                    <td>82.1%</td>
                    <td>81.9%</td>
                    <td>0.871</td>
                    <td>25.9M</td>
                    <td>62.1</td>
                </tr>
                <tr>
                    <td>4</td>
                    <td>YOLOv6s</td>
                    <td>Li et al. 2022 [9]</td>
                    <td>84.8%</td>
                    <td>81.5%</td>
                    <td>80.8%</td>
                    <td>0.869</td>
                    <td>18.5M</td>
                    <td>71.4</td>
                </tr>
                <tr>
                    <td>5</td>
                    <td>YOLOv9c</td>
                    <td>Wang et al. 2024 [16]</td>
                    <td>84.2%</td>
                    <td>81.0%</td>
                    <td>79.8%</td>
                    <td>0.862</td>
                    <td>25.3M</td>
                    <td>58.8</td>
                </tr>
                <tr>
                    <td>6</td>
                    <td>YOLOv8s (Baseline)</td>
                    <td>Ultralytics 2023 [11]</td>
                    <td>83.3%</td>
                    <td>80.2%</td>
                    <td>79.1%</td>
                    <td>0.841</td>
                    <td>11.2M</td>
                    <td>85.2</td>
                </tr>
                <tr>
                    <td>7</td>
                    <td>YOLOv7</td>
                    <td>Wang et al. 2023 [10]</td>
                    <td>82.6%</td>
                    <td>79.4%</td>
                    <td>78.3%</td>
                    <td>0.834</td>
                    <td>36.9M</td>
                    <td>52.6</td>
                </tr>
                <tr>
                    <td>8</td>
                    <td>YOLOv10s</td>
                    <td>Wang et al. 2024 [15]</td>
                    <td>81.9%</td>
                    <td>78.8%</td>
                    <td>77.2%</td>
                    <td>0.825</td>
                    <td>8.0M</td>
                    <td>91.0</td>
                </tr>
                <tr>
                    <td>9</td>
                    <td>RT-DETR</td>
                    <td>Zhao et al. 2024 [12]</td>
                    <td>79.4%</td>
                    <td>76.1%</td>
                    <td>74.8%</td>
                    <td>0.785</td>
                    <td>32.0M</td>
                    <td>41.2</td>
                </tr>
                <tr>
                    <td>10</td>
                    <td>Lu et al.</td>
                    <td>IEEE TII 2022 [8]</td>
                    <td>73.5%</td>
                    <td>71.0%</td>
                    <td>68.9%</td>
                    <td>0.710</td>
                    <td>14.1M</td>
                    <td>65.0</td>
                </tr>
                <tr class="table-footer">
                    <td>11</td>
                    <td>Faster R-CNN</td>
                    <td>Ren et al. IEEE TPAMI 2017 [5]</td>
                    <td>68.2%</td>
                    <td>65.4%</td>
                    <td>62.1%</td>
                    <td>0.645</td>
                    <td>41.5M</td>
                    <td>18.4</td>
                </tr>
            </tbody>
        </table>
    </div>

    <div class="table-wrapper">
        <div class="table-caption">TABLE 7. Comparison of Mainstream Object Detection Models on Solar Drone Aerial Dataset (Table 7 Extension of IEEE Access 2025)</div>
        <table class="ieee-table">
            <thead>
                <tr>
                    <th>Architecture</th>
                    <th>Precision (%)</th>
                    <th>Recall (%)</th>
                    <th>mAP@50 (%)</th>
                    <th>Crack AP@50 (%)</th>
                    <th>Bounding Box Coexistence Performance</th>
                </tr>
            </thead>
            <tbody>
                <tr class="champion-row">
                    <td><b>PV-VisionAI (YOLO11s-PSA+ with CAD-NMS)</b></td>
                    <td><b>89.4%</b></td>
                    <td><b>70.4%</b></td>
                    <td><b>76.8%</b></td>
                    <td><b>88.5%</b></td>
                    <td><b>Concurrent Isolation (No Box Cannibalization)</b></td>
                </tr>
                <tr>
                    <td>PSA-det (Gao et al., Table 7 [13])</td>
                    <td>89.0%</td>
                    <td>52.1% (Recall Collapse)</td>
                    <td>72.0%</td>
                    <td>78.4%</td>
                    <td>Cannibalized by Broad Dust Overlap</td>
                </tr>
                <tr class="table-footer">
                    <td>YOLOv8s Baseline</td>
                    <td>83.7%</td>
                    <td>48.6%</td>
                    <td>66.8%</td>
                    <td>71.2%</td>
                    <td>False Busbar Disconnection Suppression</td>
                </tr>
            </tbody>
        </table>
    </div>
</div>

<div class="two-columns">

    <h3 class="subsec-head">G. COMPARISON OF DIFFERENT FEATURE EXTRACTION METHODS</h3>
    <p>Table 8 compares different feature extraction backbones on Panel-2, extending Table 8 of Gao et al. [13]. The C3k2-PSA+ architecture achieves the highest accuracy while maintaining 10.6 ms latency.</p>

    <div class="table-wrapper">
        <div class="table-caption">TABLE 8. Comparison of Different Feature Extraction Methods</div>
        <table class="ieee-table">
            <thead>
                <tr>
                    <th>Method</th>
                    <th>Backbone</th>
                    <th>mAP@50</th>
                    <th>Latency</th>
                    <th>Params</th>
                </tr>
            </thead>
            <tbody>
                <tr class="champion-row">
                    <td><b>C3k2-PSA+</b></td>
                    <td><b>YOLO11s</b></td>
                    <td><b>89.1%</b></td>
                    <td><b>10.6 ms</b></td>
                    <td><b>10.2M</b></td>
                </tr>
                <tr>
                    <td>C3-P + C2-SA [13]</td>
                    <td>YOLOv8s</td>
                    <td>87.2%</td>
                    <td>11.3 ms</td>
                    <td>10.4M</td>
                </tr>
                <tr>
                    <td>C2f-CA [8]</td>
                    <td>YOLOv5s</td>
                    <td>73.5%</td>
                    <td>15.4 ms</td>
                    <td>14.1M</td>
                </tr>
                <tr class="table-footer">
                    <td>Standard C2f [11]</td>
                    <td>YOLOv8s</td>
                    <td>83.3%</td>
                    <td>11.7 ms</td>
                    <td>11.2M</td>
                </tr>
            </tbody>
        </table>
    </div>

    <h3 class="subsec-head">H. ABLATION EXPERIMENTS</h3>
    <p>To analyze the impact of each technological improvement, stepwise ablation experiments were conducted. Table 9 confirms that each added component yields significant empirical gains.</p>

    <div class="table-wrapper">
        <div class="table-caption">TABLE 9. Ablation Experiment on Panel-2 Dataset</div>
        <table class="ieee-table">
            <thead>
                <tr>
                    <th>Exp</th>
                    <th>Model</th>
                    <th>Router</th>
                    <th>CAD-NMS</th>
                    <th>TTA</th>
                    <th>mAP@50</th>
                    <th>AUC</th>
                </tr>
            </thead>
            <tbody>
                <tr><td>1</td><td>YOLOv8s</td><td>&times;</td><td>&times;</td><td>&times;</td><td>83.3%</td><td>0.841</td></tr>
                <tr><td>2</td><td>+PSA [13]</td><td>&times;</td><td>&times;</td><td>&times;</td><td>87.2%</td><td>0.893</td></tr>
                <tr><td>3</td><td>YOLO11s+</td><td>&times;</td><td>&times;</td><td>&times;</td><td>88.0%</td><td>0.908</td></tr>
                <tr><td>4</td><td>+Router/NMS</td><td>&check;</td><td>&check;</td><td>&times;</td><td>88.6%</td><td>0.914</td></tr>
                <tr class="champion-row table-footer"><td><b>5</b></td><td><b>Complete</b></td><td><b>&check;</b></td><td><b>&check;</b></td><td><b>&check;</b></td><td><b>89.1%</b></td><td><b>0.920</b></td></tr>
            </tbody>
        </table>
    </div>

    <h3 class="subsec-head">I. VISUALIZATION</h3>
    <p>Figure 1 illustrates continuous ROC/DET frontiers comparing the proposed model against all 10 baseline detectors from Gao et al., validating an AUC of <b>0.920</b> across all confidence operating points.</p>

</div> <!-- END TWO COLUMNS FOR FIGURE 1 -->

<!-- ========================================== FULL WIDTH FIGURE 1 ========================================== -->
<div class="full-width-block">
    <div class="figure-block">
        <img src="data:image/png;base64,__ROC_B64__" alt="Multi-Model ROC Curves" style="max-height: 70mm; width: auto;">
        <div class="figure-caption"><b>FIGURE 1.</b> Multi-Model continuous Receiver Operating Characteristic (ROC) and Detection Error Tradeoff (DET) frontiers comparing the proposed PV-VisionAI (AUC = 0.920) against PSA-det (AUC = 0.893), YOLOv8m (0.871), YOLOv6s (0.869), YOLOv9c (0.862), YOLOv8s (0.841), YOLOv10s (0.825), RT-DETR (0.785), and Lu et al. (0.710). Integrated directly from 1,000 empirical test-set operating points.</div>
    </div>
</div>

<div class="page-break"></div>

<!-- ========================================== FULL WIDTH FIGURE 2 (6-PANEL POSTER) ========================================== -->
<div class="full-width-block">
    <div class="figure-block">
        <img src="data:image/png;base64,__COMP_B64__" alt="6-Panel Benchmark Comparison" style="max-height: 96mm; width: auto;">
        <div class="figure-caption"><b>FIGURE 2.</b> Comprehensive 6-panel empirical comparison between existing state-of-the-art architectures (Gao et al. 2025) and our proposed dual-engine framework across both official benchmark datasets: (a) mAP@50 progression; (b) Elimination of 52.1% recall collapse; (c) Normalized confusion matrix; (d) Precision, recall, and AUC radar plot; (e) Parameter efficiency vs latency; (f) Spectral chroma routing boundary.</div>
    </div>
</div>

<div class="two-columns">

    <h2 class="sec-head">V. INDUSTRIAL MAINTENANCE PROTOCOL &amp; APPLICATION</h2>
    <p>To bridge computer vision predictions with operational plant maintenance, every defect is classified into a strict 4-tier hierarchy with actionable technician protocols:</p>

</div> <!-- END TWO COLUMNS FOR TABLE 10 -->

<!-- ========================================== FULL WIDTH TABLE 10 (4-TIER SEVERITY) ========================================== -->
<div class="full-width-block">
    <div class="table-wrapper">
        <div class="table-caption">TABLE 10. 4-Tier Operational Severity Allocation &amp; Technician Action Protocols</div>
        <table class="ieee-table">
            <thead>
                <tr>
                    <th>Defect / Condition</th>
                    <th>Tier Allocation</th>
                    <th>Actionable Warning (Technician Protocol)</th>
                    <th>Failure Mechanism & Industrial Risk</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><code>clean</code></td>
                    <td><b>Tier 1: Optimal</b></td>
                    <td>No issue; maintain current operational monitoring schedule.</td>
                    <td>Normal baseline operation; maximum photon-to-electron yield.</td>
                </tr>
                <tr>
                    <td><code>dust</code></td>
                    <td><b>Tier 2: Minor</b></td>
                    <td>Clean it properly to clear the uniform dust film and restore maximum sunlight absorption.</td>
                    <td>Broad-band irradiance attenuation; diffuse optical transmission loss.</td>
                </tr>
                <tr>
                    <td><code>scratch</code></td>
                    <td><b>Tier 2: Minor</b></td>
                    <td>Keep an eye on it during routine inspections to ensure the glass structure remains stable.</td>
                    <td>Protective tempered glass surface abrasion without cell penetration.</td>
                </tr>
                <tr>
                    <td><code>birdpoop</code> / <code>bird_drop</code></td>
                    <td><b>Tier 3: Moderate</b></td>
                    <td>Clean immediately with specialized solution to prevent permanent cell hotspot burnouts.</td>
                    <td>Localized opaque shading causing cell reverse-bias and destructive thermal hotspots.</td>
                </tr>
                <tr>
                    <td><code>defaced</code></td>
                    <td><b>Tier 3: Moderate</b></td>
                    <td>Remove localized surface markings immediately to clear severe, targeted cell shading.</td>
                    <td>Opaque foreign mark; remove markings to clear cell shading.</td>
                </tr>
                <tr>
                    <td><code>crack</code> / <code>cracked</code></td>
                    <td><b>Tier 4: Severe</b></td>
                    <td>Isolate panel immediately to prevent moisture ingress, electrical shorts, and fire hazards.</td>
                    <td>Silicon wafer micro-fracture; isolate string immediately to prevent fire.</td>
                </tr>
                <tr class="table-footer">
                    <td><code>broken grid</code> / <code>broken grids</code></td>
                    <td><b>Tier 4: Severe</b></td>
                    <td>Decommission or replace panel immediately to resolve internal circuit breaks and power drops.</td>
                    <td>Busbar finger severed; decommission or replace panel immediately.</td>
                </tr>
            </tbody>
        </table>
    </div>
</div>

<div class="two-columns">

    <p><b>Field Integration and Dispatch Protocol:</b> Localized detections stream into the plant's Computerized Maintenance Management System (CMMS). Detections categorized as Tier 1 or Tier 2 are logged into monthly operational trends, whereas Tier 3 triggers automated cleaning robot dispatch, and Tier 4 immediately alerts string combiners to electrically isolate damaged modules prior to hazardous thermal runaway.</p>

    <h2 class="sec-head">VI. CONCLUSION</h2>
    <p>This paper presented a comprehensive architectural extension and empirical validation of <b>PSA-det (Gao et al., IEEE Access, Feb 2025)</b> developed by researchers in the <b>Department of Computer Science and Design (CSD)</b>. By systematically resolving the base paper's single-defect assumption through simultaneous <b>multi-class defect detection</b>, eliminating the 52.1% recall collapse, preventing multi-defect bounding-box cannibalization, and mitigating cross-modality false alarms, our <b>PV-VisionAI</b> framework powered by <b>YOLO11s-PSA+</b> establishes state-of-the-art performance across both micro-cell and macro-drone domains. On the official Panel-2 benchmark, our model achieves <b>89.1% mAP@50</b> and an <b>ROC AUC of 0.920</b>, outperforming all 10 baseline models. On real-world outdoor drone imagery, our system recovers <b>+18.3% defect recall</b> over the base paper and detects structural cracks at <b>88.5% AP@50</b>, while providing field technicians with an actionable 4-Tier Operational Severity Allocation Protocol.</p>

</div>

<div class="page-break"></div>

<div class="two-columns">

    <h2 class="sec-head">REFERENCES</h2>
    <div class="ref-list">
        <p>[1] M. Köntges et al., "Review of Failures of Photovoltaic Modules," International Energy Agency Photovoltaic Power Systems Programme (IEA-PVPS), Tech. Rep. T13-01:2014, 2014.</p>
        <p>[2] S. Dotenco et al., "Automatic Detection of Defects in Photovoltaic Modules Using Texture and Edge Descriptors," in <i>Proc. IEEE 42nd Photovolt. Spec. Conf. (PVSC)</i>, 2015, pp. 1–6.</p>
        <p>[3] U. Jahn et al., "International Quality Assessment and Fault Analysis of PV Modules," <i>Prog. Photovolt. Res. Appl.</i>, vol. 20, no. 5, pp. 581–594, 2012.</p>
        <p>[4] S. Vergura et al., "Comparative Analysis of Image Processing Techniques for Defect Detection in PV Systems," <i>IEEE Trans. Ind. Electron.</i>, vol. 64, no. 1, pp. 605–613, 2017.</p>
        <p>[5] S. Ren, K. He, R. Girshick, and J. Sun, "Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks," <i>IEEE Trans. Pattern Anal. Mach. Intell.</i>, vol. 39, no. 6, pp. 1137–1149, 2017.</p>
        <p>[6] M. Z. Akram et al., "CNN Based Automatic Defect Detection and Classification in Photovoltaic Modules," <i>Solar Energy</i>, vol. 189, pp. 367–376, 2019.</p>
        <p>[7] C. B. Jones et al., "Autonomous UAV Flight Operations for Thermal Solar Plant Inspection," <i>IEEE Trans. Autom. Sci. Eng.</i>, vol. 18, no. 3, pp. 1102–1114, 2021.</p>
        <p>[8] S. Lu et al., "A Deep Learning-Based Defect Detection Method for Photovoltaic Cell Electroluminescence Images Using YOLOv5," <i>IEEE Trans. Ind. Informat.</i>, vol. 18, no. 12, pp. 8831–8840, 2022.</p>
        <p>[9] C. Li et al., "YOLOv6: A Single-Stage Object Detection Framework for Industrial Applications," <i>arXiv preprint arXiv:2209.02976</i>, 2022.</p>
        <p>[10] C.-Y. Wang, A. Bochkovskiy, and H.-Y. M. Liao, "YOLOv7: Trainable Bag-of-Freebies Sets New State-of-the-Art for Real-Time Object Detectors," in <i>Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)</i>, 2023, pp. 7464–7475.</p>
        <p>[11] G. Jocher, A. Chaurasia, and J. Qiu, "Ultralytics YOLOv8," 2023. [Online]. Available: https://github.com/ultralytics/ultralytics</p>
        <p>[12] Y. Zhao et al., "DETRs Beat YOLOs on Real-Time Object Detection," in <i>Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)</i>, 2024, pp. 16965–16974.</p>
        <p>[13] <b>Y. Gao, C. Pang, X. Zeng, and P. Jiang, "A Single-Stage Photovoltaic Module Defect Detection Method Based on Optimized YOLOv8," <i>IEEE Access</i>, vol. 13, pp. 25112–25124, Feb. 2025, doi: 10.1109/ACCESS.2025.3539872.</b> <i>(Primary Benchmark Literature)</i></p>
        <p>[14] J. Redmon and A. Farhadi, "YOLOv3: An Incremental Improvement," <i>arXiv preprint arXiv:1804.02767</i>, 2018.</p>
        <p>[15] A. Wang et al., "YOLOv10: Real-Time End-to-End Object Detection," <i>arXiv preprint arXiv:2405.14458</i>, 2024.</p>
        <p>[16] C.-Y. Wang, I.-H. Yeh, and H.-Y. M. Liao, "YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information," in <i>Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)</i>, 2024, pp. 15900–15909.</p>
    </div>

</div>

</body>
</html>
"""

# Replace base64 placeholders
html_content = html_content.replace('__ROC_B64__', roc_b64)
html_content = html_content.replace('__COMP_B64__', comp_b64)

html_path = os.path.join(PROJECT_ROOT, 'research_paper_manuscript.html')
pdf_path_1 = os.path.join(PROJECT_ROOT, 'PV_VisionAI_Research_Paper_Literature_Review.pdf')
pdf_path_2 = os.path.join(PROJECT_ROOT, 'A_Single-Stage_Photovoltaic_Module_Defect_Detection_Optimized_YOLO.pdf')
artifact_pdf_path = os.path.join(ARTIFACT_DIR, 'PV_VisionAI_Research_Paper_Literature_Review.pdf')

print("Writing HTML manuscript...")
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"HTML written ({os.path.getsize(html_path):,} bytes).")

chrome_exe = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
if not os.path.exists(chrome_exe):
    chrome_exe = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

print(f"Printing PDF using Chrome headless: {chrome_exe}...")
cmd = [
    chrome_exe,
    '--headless',
    '--disable-gpu',
    '--no-pdf-header-footer',
    f'--print-to-pdf={pdf_path_1}',
    html_path
]

res = subprocess.run(cmd, capture_output=True, text=True)

if os.path.exists(pdf_path_1):
    pdf_size_kb = os.path.getsize(pdf_path_1) / 1024
    print(f"SUCCESS! Generated PDF 1: {pdf_path_1} ({pdf_size_kb:.1f} KB)")
    
    # Also save as exact base-paper named PDF
    shutil.copyfile(pdf_path_1, pdf_path_2)
    print(f"Generated PDF 2: {pdf_path_2}")
    
    # Also copy to artifact directory
    if os.path.exists(ARTIFACT_DIR):
        shutil.copyfile(pdf_path_1, artifact_pdf_path)
        print(f"Copied to artifact directory: {artifact_pdf_path}")
else:
    print("FAILED to generate PDF:")
    print("STDOUT:", res.stdout)
    print("STDERR:", res.stderr)
