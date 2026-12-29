"""
Creates TWO deliverables from PV_VisionAI_IEEE_Paper_marked.docx:
  1. PV_VisionAI_IEEE_Paper_Marked_Complete.docx
     - Preserves all original images, tables, equations, and red/blue underlines
     - Adds a color-coded Legend box at the top
     - Highlights newly caught (missed) issues in yellow and inserts [CHG-XX] reference tags
       matching PV_VisionAI_Exact_Change_Guide.pdf
  2. PV_VisionAI_Exact_Change_Guide.pdf
     - Complete line-by-line Change-Guide PDF showing exact Location, Action
       (REPLACE / ADD / UPDATE TABLE / UPDATE DIAGRAM / REMOVE), Current Text,
       and Exact Corrected Replacement Text for every single marked and missed item.
     - Explicitly retains unnecessary marks (verified-correct blue-dashed rows)
       and labels them REMOVE.
"""

import os
import subprocess
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
SRC_DOCX = os.path.join(PROJECT_ROOT, "PV_VisionAI_IEEE_Paper_marked.docx")
OUT_DOCX = os.path.join(PROJECT_ROOT, "PV_VisionAI_IEEE_Paper_Marked_Complete.docx")
OUT_HTML = os.path.join(PROJECT_ROOT, "PV_VisionAI_Exact_Change_Guide.html")
OUT_PDF = os.path.join(PROJECT_ROOT, "PV_VisionAI_Exact_Change_Guide.pdf")


# ==============================================================================
# PART 1: BUILD PV_VisionAI_IEEE_Paper_Marked_Complete.docx
# ==============================================================================
def add_tag_run(paragraph, text, color_rgb=(0, 90, 160), hl=WD_COLOR_INDEX.YELLOW):
    r = paragraph.add_run(f" {text} ")
    r.bold = True
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(*color_rgb)
    if hl is not None:
        r.font.highlight_color = hl
    return r


def highlight_substring_in_paragraph(paragraph, substr, tag_text, hl=WD_COLOR_INDEX.YELLOW):
    """Safely adds yellow highlight to any run matching substr and appends [tag_text]."""
    matched = False
    for r in paragraph.runs:
        if substr.lower() in r.text.lower():
            r.font.highlight_color = hl
            matched = True
    if matched:
        add_tag_run(paragraph, tag_text, color_rgb=(150, 0, 0), hl=hl)
    return matched


def make_legend_box(doc):
    """Insert a neat legend table at the very top of the document."""
    p_first = doc.paragraphs[0]
    tbl = doc.add_table(rows=1, cols=1)
    cell = tbl.cell(0, 0)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="FEF9C3"/>')
    cell._tc.get_or_add_tcPr().append(shd)
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="12" w:space="0" w:color="D97706"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="D97706"/>'
        f'<w:bottom w:val="single" w:sz="12" w:space="0" w:color="D97706"/>'
        f'<w:right w:val="single" w:sz="12" w:space="0" w:color="D97706"/>'
        f'</w:tcBorders>'
    )
    cell._tc.get_or_add_tcPr().append(tcBorders)

    p = cell.paragraphs[0]
    r1 = p.add_run("COMPLETE MARKED AUDIT COPY  —  Cross-referenced to PV_VisionAI_Exact_Change_Guide.pdf\n")
    r1.bold = True
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = RGBColor(15, 23, 42)
    r2 = p.add_run(
        "• Red solid underline = Originally marked in PV_VisionAI_IEEE_Paper_marked.docx (needs REPLACE / UPDATE / REMOVE).\n"
        "• Blue dashed underline = Originally marked to verify (VERIFIED CORRECT — see PDF: REMOVE mark, keep values).\n"
        "• Yellow highlight = NEWLY CAUGHT / MISSED issues found during our line-by-line audit (matched to [CHG-XX] IDs).\n"
        "• Purple/Teal [CHG-XX] tags = Reference ID pointing to the exact replacement text in PV_VisionAI_Exact_Change_Guide.pdf."
    )
    r2.font.size = Pt(8.2)
    r2.font.color.rgb = RGBColor(51, 65, 85)

    # Move table to top of body (before first paragraph)
    p_first._p.addprevious(tbl._tbl)
    spacer = p_first.insert_paragraph_before("")
    spacer.paragraph_format.space_after = Pt(4)


def build_marked_docx():
    doc = Document(SRC_DOCX)
    make_legend_box(doc)

    # Iterate through paragraphs and attach matching [CHG-XX] tags & yellow highlights for missed items
    for p in doc.paragraphs:
        txt = p.text.strip()
        if not txt:
            continue

        # Already-marked items — attach clean [CHG-XX] reference tags
        if "Vasantha" in txt and "Student 3" in txt:
            add_tag_run(p, "[CHG-01: REPLACE]", (185, 28, 28), None)
        elif txt == "[Institution name, City, India]":
            add_tag_run(p, "[CHG-02: REMOVE]", (185, 28, 28), None)
        elif txt.startswith("Abstract—"):
            add_tag_run(p, "[CHG-03: REPLACE — also add 4-scale P2-P5 & C2PSA]", (185, 28, 28), WD_COLOR_INDEX.YELLOW)
        elif txt.startswith("Index Terms—"):
            add_tag_run(p, "[CHG-04: REPLACE]", (185, 28, 28), None)
        elif "PSA in the base paper means partial spatial attention" in txt:
            add_tag_run(p, "[CHG-05: REPLACE]", (185, 28, 28), None)
        elif "Polarized self-attention [5] works on channels" in txt:
            highlight_substring_in_paragraph(p, "9.4 million", "[CHG-07: UPDATE -> 9.46M]")
            add_tag_run(p, "[CHG-06: REPLACE]", (185, 28, 28), None)
        elif "Fig. 1 shows the five stages." in txt:
            highlight_substring_in_paragraph(p, "so a panel model is never asked", "[CHG-09: MISSED — both engines run in 'both' mode]")
            add_tag_run(p, "[CHG-08: UPDATE + ADD Pre-Proc/Open-Set]", (185, 28, 28), None)
        elif txt.startswith("Fig. 1."):
            add_tag_run(p, "[CHG-10: UPDATE DIAGRAM Fig.1]", (185, 28, 28), None)
        elif "We measure this with the standard deviation" in txt:
            add_tag_run(p, "[CHG-11: REPLACE Eq.(1) desc]", (185, 28, 28), None)
        elif txt.startswith("where p runs over the pixels."):
            add_tag_run(p, "[CHG-12: REPLACE + note Bird-189 σ=6.34]", (185, 28, 28), None)
        elif txt.startswith("C. YOLO11s with Polarized"):
            add_tag_run(p, "[CHG-13: REPLACE -> C2PSA & 4-Scale]", (185, 28, 28), None)
        elif txt.startswith("Both engines follow Fig. 2."):
            add_tag_run(p, "[CHG-14: REPLACE -> 4 scales P2-P5, 9.58M, 18.7MB]", (185, 28, 28), None)
        elif txt.startswith("Fig. 2."):
            add_tag_run(p, "[CHG-15: UPDATE DIAGRAM Fig.2 -> 4-scale, no extra PSA]", (185, 28, 28), None)
        elif txt.startswith("The attention block (Fig. 3)"):
            add_tag_run(p, "[CHG-16: REMOVE/REPLACE Eq.2-3 & Fig.3]", (185, 28, 28), None)
        elif txt.startswith("Fig. 3."):
            add_tag_run(p, "[CHG-16: REMOVE/REPLACE Fig.3]", (185, 28, 28), None)
        elif "Lines 3 to 6 remove boxes" in txt:
            highlight_substring_in_paragraph(p, "outer 2.5%", "[CHG-18: MISSED — clarify edge condition & busbar/clean gates]")
            add_tag_run(p, "[CHG-17: UPDATE Algorithm 1]", (185, 28, 28), None)
        elif "We use the two public datasets" in txt:
            add_tag_run(p, "[CHG-20: REPLACE 'close-up colour' -> near-monochrome]", (185, 28, 28), None)
        elif txt.startswith("TABLE IIIDatasets") or txt.startswith("TABLE III"):
            add_tag_run(p, "[CHG-21: UPDATE TABLE III — add Val row & fix counts]", (185, 28, 28), WD_COLOR_INDEX.YELLOW)
        elif "The networks start from COCO weights" in txt:
            add_tag_run(p, "[CHG-22: REPLACE + ADD full hyperparams table]", (185, 28, 28), WD_COLOR_INDEX.YELLOW)
        elif txt.startswith("† Read from the bar chart"):
            add_tag_run(p, "[CHG-24: REMOVE footnote — values verified exact for best.pt Ep.133!]", (29, 78, 216), None)
        elif "The gap between our validation result" in txt:
            add_tag_run(p, "[CHG-25: REMOVE mark — 71.1% verified exact (71.10%, best.pt Ep.133)]", (29, 78, 216), None)
        elif txt.startswith("Fig. 7."):
            add_tag_run(p, "[CHG-26: REMOVE mark — Fig.7(b) val diamond (70.0, 70.2) is EXACT for Ep.133]", (29, 78, 216), None)
        elif "Fig. 8 explains most of the loss." in txt:
            add_tag_run(p, "[CHG-27: MISSED — ADD per-class P/R/AP50/AP50-95 table & 4 real figs]", (150, 0, 0), WD_COLOR_INDEX.YELLOW)
        elif "Seven printed images are far too few" in txt:
            add_tag_run(p, "[CHG-28: MISSED — ADD raw Bird-189 dust σ=6.34!]", (150, 0, 0), WD_COLOR_INDEX.YELLOW)
        elif txt.startswith("F. Use in a Plant"):
            add_tag_run(p, "[CHG-19: MISSED — ADD Sec. III-G Streamlit App, CLAHE, Rectify & Open-Set]", (150, 0, 0), WD_COLOR_INDEX.YELLOW)
        elif txt.startswith("We presented PV-VisionAI, a framework"):
            add_tag_run(p, "[CHG-29: UPDATE dual-engine wording]", (185, 28, 28), None)
        elif txt.startswith("[5]") and "Polarized self-attention" in txt:
            add_tag_run(p, "[CHG-30: REMOVE ref [5] — optionally add CLAHE/Streamlit/Baidu refs]", (185, 28, 28), None)
        elif "Table II assigns each class a tier" in txt:
            add_tag_run(p, "[CHG-31: MINOR — align 'bird_drop'/'cracked' label naming]", (120, 53, 15), WD_COLOR_INDEX.YELLOW)

    # Also tag tables cleanly
    tables = doc.tables
    # Because we inserted a legend table at index 0, original tables are shifted by +1!
    def tag_cell(tbl_idx, r_idx, c_idx, text, rgb=(185, 28, 28), hl=None):
        if tbl_idx < len(tables):
            t = tables[tbl_idx]
            if r_idx < len(t.rows) and c_idx < len(t.rows[r_idx].cells):
                p = t.rows[r_idx].cells[c_idx].paragraphs[0]
                add_tag_run(p, text, rgb, hl)

    # Table 1 (was 0): Related studies
    tag_cell(1, 6, 1, "[CHG-06b]", (185, 28, 28), None)
    # Table 2 (was 1): Algorithm 1
    tag_cell(2, 0, 0, "[CHG-17: ADD busbar>=4 & clean gate]", (150, 0, 0), WD_COLOR_INDEX.YELLOW)
    # Table 4 (was 3): Datasets Table III
    tag_cell(4, 1, 1, "[CHG-20]", (185, 28, 28), None)
    tag_cell(4, 3, 1, "[CHG-21: 1,900]", (185, 28, 28), WD_COLOR_INDEX.YELLOW)
    tag_cell(4, 3, 2, "[CHG-21: 4,009]", (185, 28, 28), WD_COLOR_INDEX.YELLOW)
    tag_cell(4, 5, 2, "[CHG-21: 307]", (185, 28, 28), WD_COLOR_INDEX.YELLOW)
    # Table 6 (was 5): Table V Panel-2 — Blue dashed verified-correct rows!
    tag_cell(6, 4, 0, "[CHG-23a: REMOVE MARK - OK]", (29, 78, 216), None)
    tag_cell(6, 8, 0, "[CHG-23b: REMOVE MARK - OK]", (29, 78, 216), None)
    # Table 7 (was 6): Table VI Solar
    tag_cell(7, 5, 0, "[CHG-23c: REMOVE MARK - OK]", (29, 78, 216), None)
    tag_cell(7, 8, 1, "[CHG-24: OK 64.39]", (29, 78, 216), None)
    tag_cell(7, 9, 1, "[CHG-24: OK 70.22 Ep.133]", (29, 78, 216), None)
    # Table 9 (was 8): Table VIII Comparison
    tag_cell(9, 2, 2, "[CHG-13b: C2PSA]", (185, 28, 28), None)
    tag_cell(9, 1, 2, "[CHG-14b: 4-scale P2-P5]", (150, 0, 0), WD_COLOR_INDEX.YELLOW)

    doc.save(OUT_DOCX)
    print(f"Saved: {OUT_DOCX} ({os.path.getsize(OUT_DOCX)/1024:.1f} KB)")


# ==============================================================================
# PART 2: BUILD PV_VisionAI_Exact_Change_Guide.pdf
# ==============================================================================
CHANGES = [
    ("CHG-01", "Already Marked (Red)", "REPLACE", "Title Page — Author Line (P002)",
     "M Suleman Basha, Vasantha 1, Surya Teja, Student 3",
     "M. Suleman Basha, Yelisetty Vasantha Lakshmi, Kandukuri Surya Teja, and Madhasu Bharath Chandh"),

    ("CHG-02", "Already Marked (Red)", "REMOVE", "Title Page — Affiliation Line (P004)",
     "[Institution name, City, India]",
     "REMOVE this duplicate placeholder line completely (the real RGM College affiliation line above it is already correct)."),

    ("CHG-03", "Already Marked (Red) + Missed Detail", "REPLACE", "Abstract (P006)",
     "sends each image to one of two YOLO11s networks fitted with polarized self-attention",
     "prioritizes one of two 4-scale (P2–P5) YOLO11s networks using Ultralytics' built-in C2PSA (pointwise spatial attention) and suppresses impossible cross-domain labels (also note 9.58M params and Solar val recall 70.35% / test 66.9%)."),

    ("CHG-04", "Already Marked (Red)", "REPLACE", "Index Terms (P007)",
     "polarized self-attention",
     "pointwise spatial attention (C2PSA), 4-scale feature fusion"),

    ("CHG-05", "Already Marked (Red)", "REPLACE", "Sec. II-A Base Paper (P020)",
     "whereas our network uses polarized self-attention [5], a different module.",
     "whereas our network uses Ultralytics' built-in C2PSA (pointwise spatial attention) block [15], a different attention module from partial spatial attention."),

    ("CHG-06", "Already Marked (Red)", "REPLACE", "Sec. II-C Detectors & Attention (P030) + Table I Row 6",
     "Polarized self-attention [5] works on channels and on positions in turn... | Table I: Two YOLO11s-PSA+ engines, CAD-NMS, tiers",
     "Replace the Polarized Self-Attention [5] sentences with a 2-sentence description of Ultralytics C2PSA (Pointwise Spatial Attention) and our P2/4 (160×160) MCFF head. Update Table I Row 6 to: 'Two 4-scale YOLO11s-PSA+ engines (C2PSA, P2–P5 MCFF), CAD-NMS, 4 tiers'."),

    ("CHG-07", "Newly Caught (Missed)", "REPLACE", "Sec. II-C (P030)",
     "The small model has 9.4 million parameters",
     "The small model (yolo11s.pt) has 9.46 million parameters (9,458,752 exact) and 18.42 MB FP32 weights."),

    ("CHG-08", "Already Marked (Red)", "REPLACE", "Sec. III-A Overview (P037)",
     "An image is routed to one of two detectors.",
     "Images first optionally pass through Perspective Homography Rectification and CLAHE sun-glare equalization. In Unified Dual-Engine mode, both detectors run (Model 2 prioritized if σ_c > 15.0) and cross-domain labels are suppressed."),

    ("CHG-09", "Newly Caught (Missed)", "REPLACE", "Sec. III-A Overview (P037)",
     "so a panel model is never asked to judge a roof scene.",
     "and cross-domain class suppression ensures Model 1 micro-cell classes (scratches, defaced, broken grids) are discarded on outdoor scenes, while Model 2 classes (dust, bird_drop, cracked) are discarded on lab close-up images."),

    ("CHG-10", "Already Marked (Red) + Missed Details", "UPDATE DIAGRAM", "Fig. 1 (image1.png) & Caption (P040)",
     "Diamond shows 'σ(R - B) > 15 ?'; Box 3 implies mutually exclusive Model 1 OR Model 2; omits preprocessing & guards.",
     "Redraw Fig. 1 to: (a) add optional Rectification + CLAHE box before Router, (b) change diamond to 'σ = std(R−B) + std(G−B) > 15 ?', (c) show dual execution + cross-domain class suppression in Box 3, (d) add busbar ≥ 4 & clean gate inside Box 4."),

    ("CHG-11", "Already Marked (Red)", "REPLACE", "Sec. III-B Colour-Based Router (P043) & Eq. (1) (P044)",
     "the standard deviation of the difference between the red and blue channels, | Eq.(1): σ_c = std(I_R - I_B)",
     "the sum of standard deviations of red–blue and green–blue differences: | Eq.(1): σ_c = std(I_R − I_B) + std(I_G − I_B)."),

    ("CHG-12", "Already Marked (Red)", "REPLACE", "Sec. III-B (P045)",
     "If σ is above 15 the image goes to Model 2 (Solar), otherwise to Model 1 (Panel-2).",
     "If σ_c > 15.0, the image is treated as outdoor RGB (Model 2 prioritized; Model 1 micro-cell classes suppressed); otherwise it is treated as near-monochrome micro-cell (Model 1 prioritized; Model 2 outdoor classes suppressed)."),

    ("CHG-13", "Already Marked (Red)", "REPLACE", "Sec. III-C Heading (P046) & Table VIII Row 2",
     "C. YOLO11s with Polarized Self-Attention | Table VIII: Polarized self-attention",
     "C. 4-Scale YOLO11s with C2PSA (YOLO11s-PSA+) | Table VIII: C2PSA (Pointwise Spatial Attention) + add Model Size (FP32): 18.76 MB (Panel-2) / 18.73 MB (Solar)."),

    ("CHG-14", "Already Marked (Red)", "REPLACE", "Sec. III-C (P047) & Table VIII Row 1",
     "strides 8, 16 and 32. Polarized self-attention refines the deepest features before the neck mixes the three scales, and three heads predict small, medium and large objects. We call this network YOLO11s-PSA+. It has 10.2 million parameters",
     "strides 4, 8, 16 and 32 (P2: 160×160, P3: 80×80, P4: 40×40, P5: 20×20). Ultralytics' built-in SPPF + 2× C2PSA refines P5 before the 4-scale MCFF bidirectional neck and decoupled Detect head ([19, 22, 25, 28]). Total parameters: 9,575,292 (9.58M, 18.76 MB) for Model 1 and 9,575,552 (9.58M, 18.73 MB) for Model 2 (+116.8K / +1.2% vs. base yolo11s.pt at 9.46M)."),

    ("CHG-15", "Already Marked (Red)", "UPDATE DIAGRAM", "Fig. 2 (image2.png) & Caption (P050)",
     "Shows only 3 heads (80×80, 40×40, 20×20) and an extra red 'Polarized self-attention (PSA)' block after SPPF+C2PSA.",
     "Redraw Fig. 2 from yolo11_pv_psa.yaml: remove the extra red Polarized Self-Attention box (keep SPPF + 2× C2PSA at P5/32), add the P2/4 (160×160) backbone skip & top-down/bottom-up MCFF branch, and show 4 decoupled Detect heads (160×160, 80×80, 40×40, 20×20)."),

    ("CHG-16", "Already Marked (Red)", "REMOVE", "Eq. (2)–(3) (P052–P056) & Fig. 3 (image3.png, P058)",
     "Polarized self-attention channel/spatial equations (2)–(3) and redrawn Fig. 3 from Liu et al. [5].",
     "REMOVE Fig. 3 and Eq. (2)–(3) (they depict Liu et al. [5] Polarized Self-Attention, which is NOT implemented in yolo11_pv_psa.yaml). Optionally replace with a compact diagram of Ultralytics C2PSA (multi-head pointwise spatial attention)."),

    ("CHG-17", "Already Marked (Red) + Missed Rules", "UPDATE TABLE", "Algorithm 1 (Table 2) & P072",
     "Line 6 continuation formatting; omits repeated busbar scratch filter and clean acceptance gate.",
     "Merge line 6 cleanly onto line 5. Add: (a) 'if count(scratches) >= 4 then remove all scratches boxes' (parallel busbar filter); (b) clarify line 11: keep 'clean' ONLY when confidence >= max(conf_thresh, 0.35) AND area_ratio >= 0.10, and purge all 'clean' if any defect survives."),

    ("CHG-18", "Newly Caught (Missed)", "REPLACE", "Sec. III-D (P072) — Border Check Detail",
     "The border is taken as the outer 2.5% of the image.",
     "Clarify exact app.py condition: near-border means (x1 < 2.5%W & x2 < 12%W) OR (y1 < 2.5%H & y2 < 12%H) OR (x2 > 97.5%W & x1 > 88%W) OR (y2 > 97.5%H & y1 > 88%H), rejecting edge artifacts with AR > 7.0 (or global AR > 16.0)."),

    ("CHG-19", "Newly Caught (Missed)", "ADD", "New Subsections III-B (Pre-Proc), III-F (Open-Set), III-G (App/Deploy)",
     "Missing from PV_VisionAI_IEEE_Paper_marked.docx.",
     "Add: (1) Perspective Homography Rectification (bilateral d=9, Canny 50/150, 7×7 close, quad >25% area, warp 320–1920 px Lanczos-4) & CLAHE (LAB L-channel, clipLimit=2.0, 8×8); (2) Optional Experimental Open-Set Saliency Detector (Laplacian, thresh 65, 9×9 ellipse open, 8% border pad, ROI std >25); (3) Streamlit + Plotly web app deployed at https://solar-panel-defectdetection.streamlit.app with 0–100% health score & CSV audit export."),

    ("CHG-20", "Already Marked (Red)", "REPLACE", "Sec. IV-A (P084) & Table III Row 1",
     "close-up colour photographs",
     "near-monochrome close-up panel photographs (std(R−B) ≈ 4.8–7.7, sum std(R−B)+std(G−B) ≈ 9.1–13.3 on raw Panel-2 samples)."),

    ("CHG-21", "Already Marked (Red) + Missed Row", "UPDATE TABLE", "Table III — Datasets (Table 4)",
     "Panel-2 Train = 1,920 | Solar Train = 1,840 | Solar test objects = 297 | No Validation row.",
     "Panel-2: Train = 1,900 | Valid = 240 | Test = 240 (Total = 2,380; 252 test objs). Solar: Train = 4,009 | Valid = 398 | Test = 230 (Total = 4,637; 307 test objs: bird_drop=79, clean=74, cracked=86, dust=68)."),

    ("CHG-22", "Already Marked (Red) + Missed Table", "UPDATE TABLE", "Sec. IV-C Training & Hyperparameters (P097)",
     "trained for 150 epochs at 640×640 with a cosine learning-rate schedule.",
     "Model 1 (Panel-2) used default linear LR (cos_lr=False, perspective=0.0, 85.7 min, ~119 batches/ep). Model 2 (Solar) used Cosine Annealing (cos_lr=True, perspective=0.001, 196.9 min, 251 batches/ep = 37,650 iters). Add full hyperparameter table (batch=16, SGD lr0=0.01/mom=0.937/wd=0.0005, warmup=3.0, close_mosaic=10, box=7.5/cls=0.5/dfl=1.5, AMP=True, seed=0)."),

    ("CHG-23a", "Already Marked (Blue Dash)", "REMOVE", "Table V (Panel-2) — YOLOv6n Row (T6R04)",
     "Blue dashed underline on: YOLOv6n | 83.0 | 74.7 | 78.5 | 78.6",
     "REMOVE the blue dashed mark — ALL values verified 100% CORRECT against IEEE Access 2025 PDF Table 6 (p. 27813). F1 = 2×83.0×74.7/(83.0+74.7) = 78.6%. Keep row unchanged."),

    ("CHG-23b", "Already Marked (Blue Dash)", "REMOVE", "Table V (Panel-2) — YOLOv5s Row (T6R08)",
     "Blue dashed underline on: YOLOv5s | 85.7 | 79.4 | 83.7 | 82.4",
     "REMOVE the blue dashed mark — ALL values verified 100% CORRECT against IEEE Access 2025 PDF Table 6 (p. 27813). F1 = 2×85.7×79.4/(85.7+79.4) = 82.4%. Keep row unchanged."),

    ("CHG-23c", "Already Marked (Blue Dash)", "REMOVE", "Table VI (Solar) — YOLOv10s Row (T7R05)",
     "Blue dashed underline on: YOLOv10s | 69.9 | 65.9 | 66.5 | 67.8",
     "REMOVE the blue dashed mark — ALL values verified 100% CORRECT against IEEE Access 2025 PDF Table 7 (p. 27813). F1 = 2×69.9×65.9/(69.9+65.9) = 67.8%. Keep row unchanged."),

    ("CHG-24", "Already Marked (Red)", "REMOVE", "Table VI (Solar) Rows 8–9 & Footnote (P108)",
     "Test: 64.4† | Val: 70.2†, 70.0, 71.1, 70.1 | Footnote: '† Read from the bar chart of our result plots'",
     "REMOVE the '†' footnote and red underlines — ALL values are VERIFIED EXACT! Test (NPZ): P=64.39%, R=66.87%, mAP50=64.87%, F1=65.63%. Val (CSV, best.pt Ep. 133 by Ultralytics fitness 0.1×mAP50+0.9×mAP50–95): P=70.22%, R=70.04%, mAP50=71.10%, mAP50–95=54.28%, F1=70.13%. (Optionally also note peak mAP50 Ep.139=71.16% & final Ep.150 R=70.35%.)"),

    ("CHG-25", "Already Marked (Red)", "REMOVE", "Sec. V-B Text (P110)",
     "between our validation result (71.1% mAP50) and our test result (64.9%)",
     "REMOVE the red underline — 71.1% (71.10% at best.pt Ep. 133) and 64.9% (64.87% test) are VERIFIED EXACT! Optionally cite '71.10% mAP50 at best.pt Epoch 133' for precision."),

    ("CHG-26", "Already Marked (Red)", "REMOVE", "Fig. 7(b) (image7.png) & Caption (P113)",
     "Validation diamond plotted at (R=70.0%, P=70.2%).",
     "REMOVE the red mark — Fig. 7(b) validation diamond (70.0%, 70.2%) is ALREADY EXACT for best.pt Epoch 133 (R=70.04%, P=70.22%)! Leave Fig. 7 unchanged."),

    ("CHG-27", "Newly Caught (Missed)", "ADD", "Sec. V — Per-Class Table & 4 Real Result Figures",
     "Missing mAP@50–95, per-class P/R, Panel-2 val note, training curves, confusion matrices, PR/R curves, real prediction grids.",
     "Add exact per-class P/R/AP50/AP50–95 table (Panel-2 test mAP50–95=45.06%, Solar test mAP50–95=49.38%, Solar val best.pt Ep.133=54.28%; also note Panel-2 val best.pt Ep.68 mAP50=84.35%, peak Ep.109=85.88%) + embed: model1/2_training_report.png, confusion_matrix_normalized.png (both), BoxR_curve.png, BoxPR_curve.png, val_batch0_pred.jpg (both)."),

    ("CHG-28", "Newly Caught (Missed)", "ADD", "Sec. V-E Router Check",
     "Only mentions cropped Fig. 6 bird_drop image giving σ = 11.9 (< 15).",
     "Also report raw uncropped sample_images/ test: Bird-189 (dust) gives σ_c = 6.34 (< 15.0) — while P180_* = 9.08, 11.12, 11.96; Crack_117 = 39.93; Bird-11 = 42.58; Clean-101 = 72.21 — strengthening the case for metadata/learned routing."),

    ("CHG-29", "Already Marked (Red)", "REPLACE", "Sec. VII Conclusion (P148)",
     "routes panel images to one of two YOLO11-based detectors",
     "uses two 4-scale (P2–P5) YOLO11s-PSA+ (C2PSA) detectors with colour-based prioritization and cross-domain label suppression."),

    ("CHG-30", "Already Marked (Red)", "REMOVE", "References — Ref. [5] (P155)",
     "[5] H. Liu, F. Liu, X. Fan, and D. Huang, 'Polarized self-attention: Towards high-quality pixel-wise regression,' 2021, arXiv:2107.00782.",
     "REMOVE Ref. [5] (not used in actual yolo11_pv_psa.yaml) and renumber citations. Optionally add Zuiderveld (1994) for CLAHE, Streamlit docs URL, and Baidu AI Studio Panel-2 URL (220416)."),

    ("CHG-31", "Newly Caught (Missed) — Minor", "REPLACE", "Table II Maintenance Tiers (Minor Naming)",
     "Uses 'bird droppings' and 'crack' while code labels use 'bird_drop' and 'cracked'.",
     "Optionally add a brief footnote noting exact dataset label identifiers ('bird_drop', 'cracked', 'broken grids') for full reproducibility."),
]


def build_change_guide_pdf():
    badge_map = {
        "REPLACE": ("b-replace", "REPLACE"),
        "REPLACE / REMOVE": ("b-remove", "REPLACE / REMOVE"),
        "ADD": ("b-add", "ADD"),
        "UPDATE TABLE": ("b-table", "UPDATE TABLE"),
        "UPDATE DIAGRAM": ("b-diag", "UPDATE DIAGRAM"),
        "REMOVE": ("b-remove", "REMOVE"),
    }

    rows_html = []
    for cid, origin, action, loc, old_txt, new_txt in CHANGES:
        bcls, btxt = badge_map.get(action, ("b-replace", action))
        row_cls = "row-remove" if "REMOVE" in action and "Blue Dash" in origin else ""
        origin_cls = "orig-red" if "Red" in origin else ("orig-blue" if "Blue" in origin else "orig-new")
        rows_html.append(f"""
        <tr class="{row_cls}">
            <td class="cid"><strong>{cid}</strong><div class="orig {origin_cls}">{origin}</div></td>
            <td class="loc">{loc}</td>
            <td class="act"><span class="badge {bcls}">{btxt}</span></td>
            <td class="old">{old_txt}</td>
            <td class="new">{new_txt}</td>
        </tr>
        """)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>PV-VisionAI Exact Change Guide</title>
<style>
    @page {{
        size: A4 landscape;
        margin: 10mm 10mm 12mm 10mm;
        @bottom-center {{
            content: "PV-VisionAI IEEE Paper — Exact Change Guide (Cross-Referenced to PV_VisionAI_IEEE_Paper_Marked_Complete.docx)  |  Page " counter(page);
            font-family: 'Segoe UI', Arial, sans-serif;
            font-size: 7.4pt;
            color: #64748B;
        }}
    }}
    * {{ box-sizing: border-box; }}
    body {{
        font-family: 'Segoe UI', Arial, sans-serif;
        font-size: 7.4pt;
        line-height: 1.26;
        color: #0F172A;
        margin: 0;
    }}
    .hero {{
        background: #0F172A;
        color: #FFFFFF;
        border-left: 6px solid #0284C7;
        border-radius: 6px;
        padding: 11px 16px;
        margin-bottom: 8px;
    }}
    .hero-kicker {{
        font-size: 7pt;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #38BDF8;
        margin-bottom: 2px;
    }}
    .hero h1 {{
        font-size: 13.5pt;
        margin: 0 0 3px 0;
    }}
    .hero p {{
        font-size: 8pt;
        color: #CBD5E1;
        margin: 0;
    }}
    .summary-strip {{
        display: flex;
        gap: 8px;
        margin-bottom: 8px;
    }}
    .sum-box {{
        flex: 1;
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-top: 3px solid #0284C7;
        border-radius: 4px;
        padding: 5px 8px;
        font-size: 7.3pt;
    }}
    .sum-box.red {{ border-top-color: #DC2626; }}
    .sum-box.blue {{ border-top-color: #2563EB; }}
    .sum-box.amber {{ border-top-color: #D97706; }}
    .sum-box.green {{ border-top-color: #059669; }}
    .sum-box .sb-hdr {{ font-size: 9pt; font-weight: 700; color: #0F172A; display: block; margin-bottom: 1px; }}

    table {{
        width: 100%;
        border-collapse: collapse;
        table-layout: fixed;
    }}
    thead {{ display: table-header-group; }}
    th {{
        background: #0F172A;
        color: #F8FAFC;
        text-align: left;
        padding: 5px 6px;
        font-size: 7.4pt;
        border: 1px solid #334155;
    }}
    td {{
        padding: 3.5px 5.5px;
        border: 1px solid #CBD5E1;
        vertical-align: top;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }}
    tr {{ page-break-inside: avoid; }}
    tr:nth-child(even) td {{ background: #F8FAFC; }}
    tr.row-remove td {{ background: #EFF6FF; }}
    td.cid {{ width: 10%; }}
    td.loc {{ width: 15%; font-weight: 600; color: #1E293B; }}
    td.act {{ width: 10%; text-align: center; }}
    td.old {{ width: 27%; color: #475569; }}
    td.new {{ width: 38%; color: #0F172A; }}

    .orig {{
        font-size: 6.2pt;
        font-weight: 600;
        margin-top: 2px;
        padding: 1px 4px;
        border-radius: 3px;
        display: inline-block;
    }}
    .orig-red {{ background: #FEE2E2; color: #991B1B; }}
    .orig-blue {{ background: #DBEAFE; color: #1E40AF; }}
    .orig-new {{ background: #FEF3C7; color: #92400E; }}

    .badge {{
        display: inline-block;
        font-size: 6.5pt;
        font-weight: 700;
        padding: 2px 5px;
        border-radius: 8px;
        text-transform: uppercase;
        white-space: nowrap;
    }}
    .b-replace {{ background: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; }}
    .b-remove {{ background: #FEE2E2; color: #991B1B; border: 1px solid #FCA5A5; }}
    .b-add {{ background: #D1FAE5; color: #065F46; border: 1px solid #6EE7B7; }}
    .b-table {{ background: #DBEAFE; color: #1E40AF; border: 1px solid #93C5FD; }}
    .b-diag {{ background: #EDE9FE; color: #5B21B6; border: 1px solid #C4B5FD; }}

    .section-note {{
        margin-top: 9px;
        background: #F0F9FF;
        border: 1px solid #BAE6FD;
        border-left: 4px solid #0284C7;
        border-radius: 4px;
        padding: 7px 11px;
        font-size: 7.6pt;
        page-break-inside: avoid;
    }}
    .section-note h3 {{
        margin: 0 0 3px 0;
        font-size: 8.4pt;
        color: #0369A1;
    }}
    .section-note p {{ margin: 0 0 2px 0; }}
</style>
</head>
<body>

<div class="hero">
    <div class="hero-kicker">Complete Line-by-Line Revision Guide &nbsp;&bull;&nbsp; Paired with PV_VisionAI_IEEE_Paper_Marked_Complete.docx</div>
    <h1>PV-VisionAI IEEE Paper &mdash; Exact Change Guide (What to Replace &amp; Where)</h1>
    <p>Covers every red underline, every blue dashed underline (unnecessary marks kept and explicitly labelled <strong>REMOVE</strong>), and every missed issue across text, equations, tables, diagrams (Figs. 1&ndash;10), and references.</p>
</div>

<div class="summary-strip">
    <div class="sum-box red"><span class="sb-hdr">Red Underlines</span>Error / outdated text already marked &rarr; REPLACE, UPDATE, or REMOVE.</div>
    <div class="sum-box blue"><span class="sb-hdr">Verified-OK Marks (6 items)</span>YOLOv6n, YOLOv5s, YOLOv10s + Solar Ep.133 val (70.2/70.0/71.1) &amp; Fig.7(b) &rarr; <strong>REMOVE mark</strong>.</div>
    <div class="sum-box amber"><span class="sb-hdr">Newly Caught (Missed)</span>Yellow highlights in DOCX (parameter count, dual-exec, busbar filter, Bird-189, missing figs).</div>
    <div class="sum-box green"><span class="sb-hdr">Total Change Entries</span>{len(CHANGES)} tracked items (CHG-01 through CHG-31) with exact locations &amp; replacements.</div>
</div>

<table>
    <thead>
        <tr>
            <th>ID &amp; Source</th>
            <th>Exact Location</th>
            <th style="text-align:center;">Action</th>
            <th>Current / Marked Text</th>
            <th>Exact Corrected Replacement / Instruction</th>
        </tr>
    </thead>
    <tbody>
        {''.join(rows_html)}
    </tbody>
</table>

<div class="section-note">
    <h3>Diagram-by-Diagram Audit Summary (Figs. 1&ndash;10 inside <code>PV_VisionAI_IEEE_Paper_marked.docx</code>)</h3>
    <p><strong>&bull; Fig. 1 (<code>image1.png</code>):</strong> UPDATE &mdash; change <code>&sigma;(R&minus;B)</code> to <code>std(R&minus;B)+std(G&minus;B)</code>, show optional Rectify/CLAHE, show dual execution + cross-domain suppression, add busbar/clean filters.</p>
    <p><strong>&bull; Fig. 2 (<code>image2.png</code>):</strong> UPDATE &mdash; redraw with 4 scales (<code>P2/4 160&times;160</code> + <code>80&times;80</code> + <code>40&times;40</code> + <code>20&times;20</code>) and remove the extra red &ldquo;Polarized self-attention&rdquo; box (use <code>SPPF + 2&times; C2PSA</code>).</p>
    <p><strong>&bull; Fig. 3 (<code>image3.png</code>):</strong> REMOVE / REPLACE &mdash; shows Liu et al. [5] Polarized Self-Attention, which is NOT in <code>yolo11_pv_psa.yaml</code>.</p>
    <p><strong>&bull; Fig. 4 (<code>image4.png</code>), Fig. 5 (<code>image5.png</code>), Fig. 6 (<code>image6.png</code>), Fig. 7 (<code>image7.png</code>), Fig. 8 (<code>image8.png</code>), Fig. 9 (<code>image9.png</code>), Fig. 10 (<code>image10.png</code>):</strong> ALL VERIFIED ACCURATE &mdash; KEEP AS-IS (Fig. 7(b) val diamond <code>(70.0%, 70.2%)</code> matches <code>best.pt</code> Epoch&nbsp;133 exactly!).</p>
</div>

</body>
</html>
"""
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)

    chrome_exe = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_exe):
        chrome_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

    res = subprocess.run([
        chrome_exe, "--headless", "--disable-gpu", "--no-pdf-header-footer",
        f"--print-to-pdf={OUT_PDF}", OUT_HTML
    ], capture_output=True, text=True)
    if res.returncode == 0 and os.path.exists(OUT_PDF):
        print(f"Saved: {OUT_PDF} ({os.path.getsize(OUT_PDF)/1024:.1f} KB)")
    else:
        print("PDF error:", res.returncode, res.stderr)


if __name__ == "__main__":
    build_marked_docx()
    build_change_guide_pdf()
