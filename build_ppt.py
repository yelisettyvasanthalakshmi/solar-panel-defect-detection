"""
Generates a clean, easy-to-explain 15-slide widescreen (16:9) PPTX for 1st Project Review:
  "Single-Stage Detection and Classification of Photovoltaic Module Defects Using YOLO11s-PSA+"
Plain, non-jargon, readable language; no completion percentages; real proof graphs included.
Output:
  PV_Defect_Detection_YOLO11s_PSA_Plus.pptx
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

# Clean Solar-Tech Color Palette
C_NAVY       = RGBColor(15, 23, 42)     # #0F172A
C_DARK_SLATE = RGBColor(30, 41, 59)     # #1E293B
C_BLUE       = RGBColor(2, 132, 199)    # #0284C7
C_BLUE_LIGHT = RGBColor(224, 242, 254)  # #E0F2FE
C_AMBER      = RGBColor(217, 119, 6)    # #D97706
C_AMBER_BG   = RGBColor(254, 243, 199)  # #FEF3C7
C_GREEN      = RGBColor(5, 150, 105)    # #059669
C_GREEN_BG   = RGBColor(209, 250, 229)  # #D1FAE5
C_RED        = RGBColor(220, 38, 38)    # #DC2626
C_RED_BG     = RGBColor(254, 226, 226)  # #FEE2E2
C_PURPLE     = RGBColor(109, 40, 217)   # #6D28D9
C_PURPLE_BG  = RGBColor(237, 233, 254)  # #EDE9FE
C_BG         = RGBColor(248, 250, 252)  # #F8FAFC
C_WHITE      = RGBColor(255, 255, 255)
C_MUTED      = RGBColor(71, 85, 105)    # #475569
C_BORDER     = RGBColor(203, 213, 225)  # #CBD5E1
C_ROW_ALT    = RGBColor(241, 245, 249)  # #F1F5F9

FONT_HEAD = "Segoe UI"
FONT_BODY = "Segoe UI"


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, title_text, category_text, slide_num):
    set_bg(slide, C_BG)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.10))
    bar.fill.solid()
    bar.fill.fore_color.rgb = C_BLUE
    bar.line.fill.background()

    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.10), Inches(13.333), Inches(0.95))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = C_WHITE
    hdr.line.color.rgb = C_BORDER
    hdr.line.width = Pt(0.75)

    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(0.20), Inches(2.9), Inches(0.28))
    pill.fill.solid()
    pill.fill.fore_color.rgb = C_BLUE_LIGHT
    pill.line.fill.background()
    tf_p = pill.text_frame
    tf_p.margin_left = tf_p.margin_right = tf_p.margin_top = tf_p.margin_bottom = 0
    tf_p.vertical_anchor = MSO_ANCHOR.MIDDLE
    p_p = tf_p.paragraphs[0]
    p_p.alignment = PP_ALIGN.CENTER
    r_p = p_p.add_run()
    r_p.text = category_text.upper()
    r_p.font.name = FONT_HEAD
    r_p.font.size = Pt(9.5)
    r_p.font.bold = True
    r_p.font.color.rgb = C_BLUE

    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.50), Inches(12.2), Inches(0.50))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title_text
    r.font.name = FONT_HEAD
    r.font.size = Pt(22)
    r.font.bold = True
    r.font.color.rgb = C_NAVY

    ft = slide.shapes.add_textbox(Inches(0.55), Inches(7.13), Inches(10.8), Inches(0.28))
    tf_f = ft.text_frame
    tf_f.margin_left = tf_f.margin_top = 0
    pf = tf_f.paragraphs[0]
    rf = pf.add_run()
    rf.text = "Single-Stage Detection and Classification of Photovoltaic Module Defects Using YOLO11s-PSA+"
    rf.font.name = FONT_BODY
    rf.font.size = Pt(9.5)
    rf.font.color.rgb = C_MUTED

    nb = slide.shapes.add_textbox(Inches(11.8), Inches(7.13), Inches(1.0), Inches(0.28))
    tf_n = nb.text_frame
    tf_n.margin_right = tf_n.margin_top = 0
    pn = tf_n.paragraphs[0]
    pn.alignment = PP_ALIGN.RIGHT
    rn = pn.add_run()
    rn.text = f"{slide_num} / 15"
    rn.font.name = FONT_HEAD
    rn.font.size = Pt(10)
    rn.font.bold = True
    rn.font.color.rgb = C_BLUE


def add_card(slide, x, y, w, h, title="", body_items=None, accent=C_BLUE, bg=C_WHITE,
             title_size=15.5, body_size=13, title_color=None):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = bg
    card.line.color.rgb = C_BORDER
    card.line.width = Pt(1)

    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y + 0.08), Inches(0.09), Inches(h - 0.16))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = accent
    stripe.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(x + 0.25), Inches(y + 0.16), Inches(w - 0.38), Inches(h - 0.28))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    first = True
    if title:
        p = tf.paragraphs[0]
        p.space_after = Pt(8)
        r = p.add_run()
        r.text = title
        r.font.name = FONT_HEAD
        r.font.size = Pt(title_size)
        r.font.bold = True
        r.font.color.rgb = title_color if title_color else accent
        first = False

    if body_items:
        for item in body_items:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.space_after = Pt(7)
            p.line_spacing = 1.22
            if isinstance(item, tuple):
                lead, rest = item
                r1 = p.add_run()
                r1.text = lead
                r1.font.name = FONT_BODY
                r1.font.size = Pt(body_size)
                r1.font.bold = True
                r1.font.color.rgb = C_NAVY
                r2 = p.add_run()
                r2.text = rest
                r2.font.name = FONT_BODY
                r2.font.size = Pt(body_size)
                r2.font.color.rgb = C_DARK_SLATE
            else:
                r = p.add_run()
                r.text = item
                r.font.name = FONT_BODY
                r.font.size = Pt(body_size)
                r.font.color.rgb = C_DARK_SLATE
    return card


def add_kpi_box(slide, x, y, w, h, value, label, sub="", accent=C_BLUE, bg=C_WHITE):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    box.adjustments[0] = 0.06
    box.fill.solid()
    box.fill.fore_color.rgb = bg
    box.line.color.rgb = accent
    box.line.width = Pt(1.5)

    tb = slide.shapes.add_textbox(Inches(x + 0.12), Inches(y + 0.12), Inches(w - 0.24), Inches(h - 0.20))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    p1.space_after = Pt(3)
    r1 = p1.add_run()
    r1.text = value
    r1.font.name = FONT_HEAD
    r1.font.size = Pt(22)
    r1.font.bold = True
    r1.font.color.rgb = accent

    p2 = tf.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.space_after = Pt(2)
    r2 = p2.add_run()
    r2.text = label
    r2.font.name = FONT_HEAD
    r2.font.size = Pt(11.5)
    r2.font.bold = True
    r2.font.color.rgb = C_NAVY

    if sub:
        p3 = tf.add_paragraph()
        p3.alignment = PP_ALIGN.CENTER
        r3 = p3.add_run()
        r3.text = sub
        r3.font.name = FONT_BODY
        r3.font.size = Pt(10)
        r3.font.color.rgb = C_MUTED


def add_styled_table(slide, x, y, w, h, headers, rows, col_widths=None, font_size=11.5, highlight_rows=None):
    highlight_rows = highlight_rows or set()
    table_shape = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = table_shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)

    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = cell.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.10)
        tf.margin_right = Inches(0.10)
        tf.margin_top = Inches(0.05)
        tf.margin_bottom = Inches(0.05)
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = h_text
        r.font.name = FONT_HEAD
        r.font.size = Pt(font_size)
        r.font.bold = True
        r.font.color.rgb = C_WHITE

    for r_idx, row in enumerate(rows):
        is_hl = r_idx in highlight_rows
        bg = C_BLUE_LIGHT if is_hl else (C_WHITE if r_idx % 2 == 0 else C_ROW_ALT)
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            tf.margin_left = Inches(0.10)
            tf.margin_right = Inches(0.10)
            tf.margin_top = Inches(0.05)
            tf.margin_bottom = Inches(0.05)
            p = tf.paragraphs[0]
            r = p.add_run()
            r.text = str(val)
            r.font.name = FONT_BODY
            r.font.size = Pt(font_size)
            r.font.bold = is_hl or (c_idx == 0)
            r.font.color.rgb = C_NAVY if is_hl else C_DARK_SLATE
    return table_shape


def add_image_fit(slide, img_path, x, y, max_w, max_h, border=True):
    if not os.path.exists(img_path):
        return None
    with Image.open(img_path) as im:
        iw, ih = im.size
    aspect = iw / ih
    w = max_w
    h = w / aspect
    if h > max_h:
        h = max_h
        w = h * aspect
    cx = x + (max_w - w) / 2.0
    cy = y + (max_h - h) / 2.0
    if border:
        frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx - 0.03), Inches(cy - 0.03), Inches(w + 0.06), Inches(h + 0.06))
        frame.fill.solid()
        frame.fill.fore_color.rgb = C_WHITE
        frame.line.color.rgb = C_BORDER
        frame.line.width = Pt(1)
    pic = slide.shapes.add_picture(img_path, Inches(cx), Inches(cy), Inches(w), Inches(h))
    return pic


prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]


# ==============================================================================
# SLIDE 1: TITLE SLIDE
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
set_bg(s1, C_NAVY)

top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
top_bar.fill.solid()
top_bar.fill.fore_color.rgb = C_BLUE
top_bar.line.fill.background()

accent_blk = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.80), Inches(1.45), Inches(0.12), Inches(3.25))
accent_blk.fill.solid()
accent_blk.fill.fore_color.rgb = C_AMBER
accent_blk.line.fill.background()

badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.10), Inches(1.45), Inches(3.7), Inches(0.42))
badge.fill.solid()
badge.fill.fore_color.rgb = C_DARK_SLATE
badge.line.color.rgb = C_BLUE
badge.line.width = Pt(1.2)
tf_b = badge.text_frame
tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
pb = tf_b.paragraphs[0]
pb.alignment = PP_ALIGN.CENTER
rb = pb.add_run()
rb.text = "FIRST PROJECT REVIEW  |  PV-VISIONAI"
rb.font.name = FONT_HEAD
rb.font.size = Pt(11.5)
rb.font.bold = True
rb.font.color.rgb = RGBColor(56, 189, 248)

tb_t = s1.shapes.add_textbox(Inches(1.10), Inches(2.08), Inches(11.3), Inches(2.0))
tf_t = tb_t.text_frame
tf_t.word_wrap = True
pt = tf_t.paragraphs[0]
pt.line_spacing = 1.15
rt = pt.add_run()
rt.text = "Single-Stage Detection and Classification of Photovoltaic Module Defects Using YOLO11s-PSA+"
rt.font.name = FONT_HEAD
rt.font.size = Pt(34)
rt.font.bold = True
rt.font.color.rgb = C_WHITE

tb_sub = s1.shapes.add_textbox(Inches(1.10), Inches(4.12), Inches(11.2), Inches(0.70))
tf_sub = tb_sub.text_frame
tf_sub.word_wrap = True
ps = tf_sub.paragraphs[0]
rs = ps.add_run()
rs.text = "An Automated AI System to Find Solar Panel Defects Faster and Catch Missed Faults in Drone Photos"
rs.font.name = FONT_BODY
rs.font.size = Pt(16.5)
rs.font.color.rgb = RGBColor(148, 163, 184)

highlights_s1 = [
    ("Algorithm Used", "YOLO11s-PSA+ (Upgraded YOLO11)", C_BLUE),
    ("Review 1 Focus", "Solar Drone Model Completed", C_GREEN),
    ("Key Problem Solved", "Missed Defects Cut Down (Recall Boost)", C_AMBER),
    ("Base Paper", "PSA-det (IEEE Access, Feb 2025)", RGBColor(56, 189, 248)),
]
for idx, (hl_t, hl_v, kc) in enumerate(highlights_s1):
    kx = 1.10 + idx * 2.90
    card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(kx), Inches(5.30), Inches(2.70), Inches(1.15))
    card.fill.solid()
    card.fill.fore_color.rgb = C_DARK_SLATE
    card.line.color.rgb = kc
    card.line.width = Pt(1.2)
    tf_k = card.text_frame
    tf_k.word_wrap = True
    tf_k.margin_left = Inches(0.14)
    tf_k.margin_top = Inches(0.14)
    pk1 = tf_k.paragraphs[0]
    rk1 = pk1.add_run()
    rk1.text = hl_t
    rk1.font.name = FONT_HEAD
    rk1.font.size = Pt(11.5)
    rk1.font.bold = True
    rk1.font.color.rgb = kc
    pk2 = tf_k.add_paragraph()
    rk2 = pk2.add_run()
    rk2.text = hl_v
    rk2.font.name = FONT_BODY
    rk2.font.size = Pt(12.5)
    rk2.font.bold = True
    rk2.font.color.rgb = RGBColor(241, 245, 249)


# ==============================================================================
# SLIDE 2: ABSTRACT
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
add_header(s2, "Abstract — What Our Project Does", "Overview", 2)

add_card(
    s2, 0.55, 1.30, 12.23, 2.30,
    title="Why This Project Matters",
    accent=C_BLUE, bg=C_WHITE, title_size=16, body_size=13.5,
    body_items=[
        ("• The Real-World Problem: ", "Solar panels lose power and can overheat when they get cracks, dust, bird droppings, or broken cell lines. Checking thousands of panels by hand takes too much time."),
        ("• Problem in Earlier Research: ", "The 2025 IEEE base paper (PSA-det) works well on lab images, but in real outdoor drone photos it misses nearly half of the defects and fails to show multiple defects on the same panel."),
    ]
)

add_card(
    s2, 0.55, 3.85, 12.23, 2.95,
    title="What We Built & What We Achieved So Far",
    accent=C_GREEN, bg=C_WHITE, title_size=16, body_size=13.5,
    body_items=[
        ("• Our Improved Method: ", "We upgraded the detector to YOLO11s-PSA+, added better multi-size defect detection, and built a smart filter that allows different defects to be detected together on one panel."),
        ("• Completed in Review 1 (Solar Drone Model): ", "We trained and tested our outdoor Solar Drone Model on 4,637 images. It raised defect detection Recall from 52.1% (base paper) to 70.35% — catching many more real faults, especially cracks (88.5% AP@50 on validation)."),
        ("• Next Goal: ", "Train the second model for lab micro-cell images, connect both models in a web dashboard, and add a panel health/risk score."),
    ]
)


# ==============================================================================
# SLIDE 3: EXISTING SOLUTION (BASE PAPER)
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
add_header(s3, "Existing Solution — Base Paper (PSA-det, 2025)", "Existing System", 3)

add_card(
    s3, 0.55, 1.30, 6.10, 5.50,
    title="How the Base Paper Works",
    accent=C_BLUE, bg=C_WHITE, title_size=16, body_size=13,
    body_items=[
        ("• Paper: ", "Y. Gao et al., 'A Single-Stage Photovoltaic Module Defect Detection Method Based on Optimized YOLOv8', IEEE Access (Feb 2025)."),
        ("• Algorithm Name: ", "PSA-det (built on top of YOLOv8)."),
        ("• Key Idea 1 (Attention): ", "Added spatial attention so the model focuses on damaged areas and ignores bright sunlight glare."),
        ("• Key Idea 2 (Small Defects): ", "Added a feature fusion head (MCFF) to catch smaller marks better than standard YOLOv8."),
        ("• Key Idea 3 (Box Shape Loss): ", "Used ShapeIoU loss so bounding boxes fit the defect shape more closely."),
    ]
)

add_card(
    s3, 6.85, 1.30, 5.93, 2.15,
    title="What the Base Paper Achieved",
    accent=C_AMBER, bg=C_WHITE, title_size=15.5, body_size=12.8,
    body_items=[
        ("• Lab Cell Dataset (Panel-2): ", "87.2% accuracy (mAP@50) — worked well."),
        ("• Outdoor Drone Dataset (Solar): ", "72.0% mAP@50, but Recall dropped to 52.1%."),
    ]
)

add_styled_table(
    s3, 6.85, 3.65, 5.93, 3.15,
    headers=["Model in Base Paper (Solar)", "Precision", "Recall (Caught)", "mAP@50"],
    rows=[
        ["PSA-det (Base Paper Best)", "89.0%", "52.1% (Very Low)", "72.0%"],
        ["YOLOv8m", "68.8%", "66.0%", "67.2%"],
        ["YOLOv8s (Standard)", "73.7%", "61.8%", "67.1%"],
        ["YOLOv6s", "73.7%", "61.8%", "67.0%"],
        ["YOLOv9c", "65.6%", "47.8%", "66.7%"],
        ["RT-DETR", "74.8%", "64.4%", "61.0%"],
    ],
    col_widths=[2.63, 1.0, 1.3, 1.0],
    font_size=11,
    highlight_rows={0}
)


# ==============================================================================
# SLIDE 4: LIMITATIONS OF EXISTING SOLUTION
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
add_header(s4, "Limitations of the Base Paper (Why We Needed to Improve It)", "Problems Found", 4)

add_card(
    s4, 0.55, 1.35, 3.90, 5.45,
    title="1. Misses Many Real Defects (Low Recall)",
    accent=C_RED, bg=C_WHITE, title_size=15.5, body_size=13,
    body_items=[
        ("• What Happened: ", "In outdoor drone photos (Solar dataset), PSA-det only caught 52.1% of real defects."),
        ("• Simple Meaning: ", "Out of 100 real broken or dirty spots, it missed nearly 48 of them."),
        ("• Why It's Dangerous: ", "Missed cracks grow worse over time and can overheat or damage the whole solar panel."),
    ]
)

add_card(
    s4, 4.72, 1.35, 3.90, 5.45,
    title="2. Can't Handle Multiple Defects Together",
    accent=C_AMBER, bg=C_WHITE, title_size=15.5, body_size=13,
    body_items=[
        ("• What Happened: ", "Standard filtering removes overlapping boxes even when they belong to different defect types."),
        ("• Real Example: ", "If a panel has both dust and a bird drop on top of it, the big dust box hides and deletes the bird drop box."),
        ("• Also: ", "One single model struggles to handle both lab scans and outdoor drone photos cleanly."),
    ]
)

add_card(
    s4, 8.88, 1.35, 3.90, 5.45,
    title="3. No Real-World Prep or Risk Score",
    accent=C_PURPLE, bg=C_WHITE, title_size=15.5, body_size=13,
    body_items=[
        ("• Tilted Photos: ", "Drone and phone photos are often taken at an angle, which confuses normal detectors."),
        ("• Sun Glare Errors: ", "Bright sunlight reflections and panel edges can cause false defect boxes."),
        ("• No Action Guide: ", "It only draws boxes—it doesn't tell the engineer how urgent the repair is."),
    ]
)


# ==============================================================================
# SLIDE 5: PROPOSED METHOD & SOLUTION
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
add_header(s5, "Proposed Solution — How Our Project Fixes These Problems", "Our Solution", 5)

add_card(
    s5, 0.55, 1.30, 5.95, 2.60,
    title="1. Upgraded AI Model (YOLO11s-PSA+)",
    accent=C_BLUE, bg=C_WHITE, title_size=15, body_size=12.5,
    body_items=[
        ("• Stronger Base: ", "Upgraded from YOLOv8 to YOLO11s with built-in attention (C2PSA) so the model focuses on defects and ignores glare."),
        ("• Extra Small-Defect Layer: ", "Added a high-detail (P2) detection layer so thin cracks are not lost when the image shrinks."),
    ]
)

add_card(
    s5, 6.78, 1.30, 6.00, 2.60,
    title="2. Catching Missed Defects (Solving Recall)",
    accent=C_GREEN, bg=C_WHITE, title_size=15, body_size=12.5,
    body_items=[
        ("• Smarter Training: ", "Used smooth Cosine learning rate and tilted-angle training data so the model handles real drone photos better."),
        ("• Multi-Size Checking: ", "Scans images at larger sizes (up to 1024 px) during testing to spot tiny or faint defects."),
    ]
)

add_card(
    s5, 0.55, 4.15, 5.95, 2.70,
    title="3. Detecting Multiple Defects Together",
    accent=C_AMBER, bg=C_WHITE, title_size=15, body_size=12.5,
    body_items=[
        ("• Smart Duplicate Filter: ", "Removes duplicate boxes of the same defect, but keeps different defect types (e.g., dust + bird drop) on the same panel."),
        ("• Two Specialist Models: ", "One model for outdoor drone photos (completed) and one for lab micro-cell images (next phase)."),
    ]
)

add_card(
    s5, 6.78, 4.15, 6.00, 2.70,
    title="4. Easier to Use in the Real Field",
    accent=C_PURPLE, bg=C_WHITE, title_size=15, body_size=12.5,
    body_items=[
        ("• Photo Cleanup: ", "Option to straighten tilted photos and balance harsh sunlight before scanning."),
        ("• Health Score & Report: ", "Gives each panel a health score, urgency level (Low to Critical), and downloadable CSV report."),
    ]
)


# ==============================================================================
# SLIDE 6: DATASETS CHOSEN
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
add_header(s6, "Datasets Chosen — What Images We Train & Test On", "Datasets", 6)

add_styled_table(
    s6, 0.55, 1.30, 12.23, 2.35,
    headers=["Dataset Name", "Type of Images", "Defect Classes", "Number of Images (Train / Val / Test)", "Review Status"],
    rows=[
        [
            "Solar Dataset\n(solar.v7i.yolov8)",
            "Outdoor Drone & Ground Color Photos",
            "4 Classes:\nbird_drop, clean, cracked, dust",
            "Total: 4,637 images\n(4,009 Train | 398 Val | 230 Test)",
            "Completed in Review 1\n(Solar Model)"
        ],
        [
            "Panel-2 Dataset\n(panel-2)",
            "Lab Micro-Cell Black & White Scans",
            "3 Classes:\nscratches, broken grids, defaced",
            "Total: 2,380 images\n(1,900 Train | 240 Val | 240 Test)",
            "Prepared for Next Phase\n(Micro-Cell Model)"
        ],
    ],
    col_widths=[2.1, 2.3, 2.6, 3.03, 2.2],
    font_size=11.5,
    highlight_rows={0}
)

add_card(
    s6, 0.55, 3.90, 6.00, 2.90,
    title="Why We Selected These Two Datasets",
    accent=C_GREEN, bg=C_WHITE, title_size=15, body_size=12.5,
    body_items=[
        ("• Exact Fair Comparison: ", "These are the exact same two benchmark datasets used in the 2025 IEEE base paper."),
        ("• Covers Full Lifecycle: ", "Panel-2 checks factory cell quality; Solar checks real outdoor solar farms using drones."),
        ("• Real Challenges Included: ", "Solar images contain sunlight glare, shadows, angled shots, and small overlapping defects."),
    ]
)

add_card(
    s6, 6.78, 3.90, 6.00, 2.90,
    title="How We Cleaned & Organized the Data",
    accent=C_BLUE, bg=C_WHITE, title_size=15, body_size=12.5,
    body_items=[
        ("• Removed Broken Pairs: ", "Used our script (arrange_datasets.py) to check every image has a matching label file."),
        ("• Clean Separation: ", "Kept Training, Validation, and Test images strictly separate so test results are honest."),
        ("• Standard YOLO Format: ", "Every defect is marked with a class name and box coordinates."),
    ]
)


# ==============================================================================
# SLIDE 7: METHODOLOGY - MODEL & TRAINING
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
add_header(s7, "Methodology (Part 1) — How Our Model Learns", "How It Works", 7)

add_card(
    s7, 0.55, 1.30, 6.15, 5.50,
    title="What Happens Inside YOLO11s-PSA+",
    accent=C_BLUE, bg=C_WHITE, title_size=15.5, body_size=12.8,
    body_items=[
        ("• Step 1 — Feature Extraction (Backbone): ", "Reads the solar panel image and pulls out edges, crack lines, dust textures, and shapes using C3k2 blocks."),
        ("• Step 2 — Focus Attention (C2PSA): ", "Highlights defective spots while toning down bright reflections and background noise."),
        ("• Step 3 — 4-Size Feature Combining (MCFF): ", "Merges features at 4 sizes (including a high-detail P2 layer) so both tiny cracks and big dust patches are visible."),
        ("• Step 4 — Prediction (Head): ", "Outputs the defect name, bounding box location, and confidence score."),
    ]
)

add_styled_table(
    s7, 6.95, 1.30, 5.83, 3.60,
    headers=["Training Setting", "Value Used for Solar Model"],
    rows=[
        ["Starting Weights", "yolo11s.pt (Pre-trained on COCO)"],
        ["Image Size", "640 × 640 pixels"],
        ["Training Epochs", "150 full rounds (epochs)"],
        ["Batch Size", "16 images at a time"],
        ["Optimizer", "SGD (Learning Rate = 0.01)"],
        ["Learning Rate Schedule", "Cosine Decay (cos_lr = True)"],
        ["Angle Augmentation", "perspective = 0.001 (Tilted drone views)"],
        ["Mosaic Augmentation", "On for 140 epochs, Off for last 10"],
    ],
    col_widths=[2.35, 3.48],
    font_size=11,
    highlight_rows={5, 6}
)

add_card(
    s7, 6.95, 5.10, 5.83, 1.70,
    title="Why These Training Settings Help",
    accent=C_GREEN, bg=C_GREEN_BG, title_size=14, body_size=12,
    body_items=[
        ("• ", "Smooth Cosine learning rate + perspective angles help the model stay accurate on tricky outdoor drone photos without forgetting small defects."),
    ]
)


# ==============================================================================
# SLIDE 8: METHODOLOGY - SMART FILTERING & USER OUTPUT
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
add_header(s8, "Methodology (Part 2) — From Raw Photo to Final Result", "Pipeline Steps", 8)

add_card(
    s8, 0.55, 1.30, 5.95, 2.65,
    title="1. Cleaning the Input Photo (Optional)",
    accent=C_BLUE, bg=C_WHITE, title_size=15, body_size=12.5,
    body_items=[
        ("• Straighten Tilted Panels: ", "Finds the 4 corners of a tilted panel and straightens it into a flat front view."),
        ("• Reduce Sun Glare: ", "Balances bright sunlight and dark shadows so hidden cracks show up clearly."),
    ]
)

add_card(
    s8, 6.78, 1.30, 6.00, 2.65,
    title="2. Smart Multi-Defect Filtering",
    accent=C_AMBER, bg=C_WHITE, title_size=15, body_size=12.5,
    body_items=[
        ("• Keeps Different Defects Together: ", "Merges duplicate boxes of the same defect, but keeps different defects (e.g., bird drop on dust) side-by-side."),
        ("• No False 'Clean' Tag: ", "If any defect is found on a panel, the system never labels that panel as 'Clean'."),
    ]
)

add_card(
    s8, 0.55, 4.18, 5.95, 2.65,
    title="3. Removing False Alarms",
    accent=C_RED, bg=C_WHITE, title_size=15, body_size=12.5,
    body_items=[
        ("• Edge & Frame Filter: ", "Ignores thin false boxes along panel borders or frames."),
        ("• Big-Box Sanity Check: ", "Rejects low-confidence crack predictions that mistakenly cover almost the entire photo."),
    ]
)

add_card(
    s8, 6.78, 4.18, 6.00, 2.65,
    title="4. Easy-to-Read Health Report",
    accent=C_GREEN, bg=C_WHITE, title_size=15, body_size=12.5,
    body_items=[
        ("• 4-Level Urgency Rating: ", "Rates panel condition from Normal → Low → Medium → Critical (fix immediately)."),
        ("• One-Click Export: ", "Saves all found defects, locations, and recommendations into a CSV report."),
    ]
)


# ==============================================================================
# SLIDE 9: TECH STACK
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
add_header(s9, "Technology Stack — Tools & Libraries Used", "Tech Stack", 9)

stack_cards = [
    ("AI & Model Training", C_BLUE, [
        ("• Python 3.12: ", "Main programming language"),
        ("• PyTorch: ", "Deep learning engine for training models"),
        ("• Ultralytics YOLO11: ", "Object detection framework"),
        ("• GPU + AMP: ", "Fast mixed-precision training"),
    ]),
    ("Image Processing & Data", C_GREEN, [
        ("• OpenCV: ", "Photo straightening, glare fix, box drawing"),
        ("• Pillow (PIL): ", "Loading and preparing image files"),
        ("• NumPy & Pandas: ", "Math calculations and CSV data handling"),
    ]),
    ("Charts & User Interface", C_AMBER, [
        ("• Streamlit: ", "Interactive web app for uploading & testing photos"),
        ("• Plotly & Matplotlib: ", "Result graphs, PR/Recall curves, and charts"),
    ]),
    ("Version Control & Hosting", C_PURPLE, [
        ("• Git & GitHub: ", "Code backup and project tracking"),
        ("• .env & .gitignore: ", "Keeps personal keys and large datasets private"),
        ("• Streamlit Cloud Setup: ", "Ready for online web deployment"),
    ]),
]

for (title, color, items), (px, py) in zip(stack_cards, [(0.55, 1.32), (6.78, 1.32), (0.55, 4.20), (6.78, 4.20)]):
    add_card(s9, px, py, 6.0, 2.65, title=title, body_items=items, accent=color, title_size=15.5, body_size=12.8)


# ==============================================================================
# SLIDE 10: METRICS
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
add_header(s10, "Evaluation Metrics — How We Measure Success", "Metrics", 10)

add_styled_table(
    s10, 0.55, 1.30, 12.23, 3.85,
    headers=["Metric", "Simple Explanation", "Why It Is Important Here"],
    rows=[
        ["Precision", "Out of all defects the AI flagged, how many were truly defects?", "Avoids false alarms so technicians don't waste time checking healthy panels."],
        ["Recall  [Main Focus]", "Out of all REAL defects on the panels, how many did the AI catch?", "Most important! If Recall is low, real cracks go unnoticed and damage panels."],
        ["mAP@50", "Overall accuracy score combining Precision, Recall, and box placement.", "Standard score used to compare our model fairly against the IEEE base paper."],
        ["mAP@50–95", "Strict accuracy score checking how tightly the box fits the defect.", "Shows whether the detected box closely covers the actual defect area."],
        ["Confusion Matrix", "A grid showing correct predictions vs. mix-ups between classes.", "Helps us see if dust is confused with clean panels, or how well cracks are caught."],
    ],
    col_widths=[2.3, 4.7, 5.23],
    font_size=11.5,
    highlight_rows={1, 2}
)

add_card(
    s10, 0.55, 5.35, 12.23, 1.48,
    title="Why Recall Is Our Most Important Proof",
    accent=C_RED, bg=C_RED_BG, title_size=14.5, body_size=12.5,
    body_items=[
        ("• ", "The base paper had high Precision (89.0%), but very low Recall (52.1%). That means it played it safe and missed nearly half the defects. Our goal was to catch far more real defects (raise Recall)."),
    ]
)


# ==============================================================================
# SLIDE 11: WORKFLOW OF PROJECT
# ==============================================================================
s11 = prs.slides.add_slide(blank_layout)
add_header(s11, "Project Workflow — Step-by-Step From Start to Finish", "Workflow", 11)

steps_wf = [
    ("1", "Collect & Clean Data", "Download Solar & Panel-2 datasets; verify all images and labels match", C_BLUE, "COMPLETED"),
    ("2", "Build Architecture", "Design YOLO11s-PSA+ with C2PSA attention & 4-scale detection head", C_BLUE, "COMPLETED"),
    ("3", "Train Solar Model", "Train Model 2 on 4,009 outdoor drone images for 150 epochs", C_GREEN, "COMPLETED"),
    ("4", "Test & Verify Recall", "Check Validation & Test results to prove the Recall issue is solved", C_GREEN, "COMPLETED"),
    ("5", "Train Micro-Cell Model", "Train Model 1 on Panel-2 lab images & connect both models", C_AMBER, "NEXT PHASE"),
    ("6", "Final App & Report", "Complete web dashboard, cloud deployment & final project report", C_PURPLE, "NEXT PHASE"),
]

for idx, (num, stitle, sdesc, scol, status) in enumerate(steps_wf):
    col = idx % 3
    row = idx // 3
    sx = 0.55 + col * 4.18
    sy = 1.45 + row * 2.75
    sw, sh = 3.85, 2.35

    card = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(sx), Inches(sy), Inches(sw), Inches(sh))
    card.adjustments[0] = 0.05
    card.fill.solid()
    card.fill.fore_color.rgb = C_WHITE
    card.line.color.rgb = scol
    card.line.width = Pt(1.75)

    circ = s11.shapes.add_shape(MSO_SHAPE.OVAL, Inches(sx + 0.18), Inches(sy + 0.18), Inches(0.54), Inches(0.54))
    circ.fill.solid()
    circ.fill.fore_color.rgb = scol
    circ.line.fill.background()
    tfc = circ.text_frame
    tfc.vertical_anchor = MSO_ANCHOR.MIDDLE
    pc = tfc.paragraphs[0]
    pc.alignment = PP_ALIGN.CENTER
    rc = pc.add_run()
    rc.text = num
    rc.font.name = FONT_HEAD
    rc.font.size = Pt(15)
    rc.font.bold = True
    rc.font.color.rgb = C_WHITE

    sp = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(sx + 2.30), Inches(sy + 0.24), Inches(1.35), Inches(0.32))
    sp.fill.solid()
    sp.fill.fore_color.rgb = C_GREEN_BG if status == "COMPLETED" else C_AMBER_BG
    sp.line.fill.background()
    tfs = sp.text_frame
    tfs.vertical_anchor = MSO_ANCHOR.MIDDLE
    ps_p = tfs.paragraphs[0]
    ps_p.alignment = PP_ALIGN.CENTER
    rs_p = ps_p.add_run()
    rs_p.text = status
    rs_p.font.name = FONT_HEAD
    rs_p.font.size = Pt(9.5)
    rs_p.font.bold = True
    rs_p.font.color.rgb = C_GREEN if status == "COMPLETED" else C_AMBER

    tb = s11.shapes.add_textbox(Inches(sx + 0.18), Inches(sy + 0.85), Inches(sw - 0.36), Inches(1.35))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.space_after = Pt(5)
    r1 = p1.add_run()
    r1.text = stitle
    r1.font.name = FONT_HEAD
    r1.font.size = Pt(15.5)
    r1.font.bold = True
    r1.font.color.rgb = C_NAVY
    p2 = tf.add_paragraph()
    p2.line_spacing = 1.2
    r2 = p2.add_run()
    r2.text = sdesc
    r2.font.name = FONT_BODY
    r2.font.size = Pt(12)
    r2.font.color.rgb = C_MUTED

    if col < 2:
        arr = s11.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(sx + sw + 0.05), Inches(sy + sh / 2 - 0.15), Inches(0.23), Inches(0.30))
        arr.fill.solid()
        arr.fill.fore_color.rgb = C_BLUE
        arr.line.fill.background()


# ==============================================================================
# SLIDE 12: RESULT - COMPLETED SOLAR MODEL (TRAINING PROOF #1)
# ==============================================================================
s12 = prs.slides.add_slide(blank_layout)
add_header(s12, "Result (Completed Solar Model) — 150-Epoch Training Proof", "Result & Proof 1", 12)

add_kpi_box(s12, 0.55, 1.20, 2.90, 1.15, "70.35%", "Final Val Recall", "Peak: 72.2% (Epoch 127)", accent=C_GREEN, bg=C_GREEN_BG)
add_kpi_box(s12, 3.65, 1.20, 2.90, 1.15, "71.16%", "Best Val mAP@50", "At Epoch 139 (Ep.150: 69.55%)", accent=C_BLUE, bg=C_BLUE_LIGHT)
add_kpi_box(s12, 6.75, 1.20, 2.90, 1.15, "53.88%", "Best mAP@50–95", "Accurate Box Placement", accent=C_PURPLE, bg=C_PURPLE_BG)
add_kpi_box(s12, 9.88, 1.20, 2.90, 1.15, "+18.25%", "Higher Recall vs Base", "52.1% → 70.35%", accent=C_AMBER, bg=C_AMBER_BG)

add_image_fit(s12, os.path.join(PROJECT_ROOT, "model2_solar_training_report.png"), 0.55, 2.50, 12.23, 4.45)


# ==============================================================================
# SLIDE 13: RESULT - RECALL ISSUE SOLVED WITH PROOFS (PROOF #2)
# ==============================================================================
s13 = prs.slides.add_slide(blank_layout)
add_header(s13, "Proof: Solar Recall Issue Solved (Our Model vs. Base Paper)", "Result & Proof 2", 13)

add_styled_table(
    s13, 0.55, 1.22, 6.35, 2.55,
    headers=["Model (Solar Drone Dataset)", "Precision", "Recall (Caught)", "mAP@50"],
    rows=[
        ["PSA-det (Base Paper Best)", "89.0%", "52.10% (Missed 48%)", "72.0%"],
        ["YOLOv8s (Base Paper Baseline)", "73.7%", "61.80%", "67.1%"],
        ["YOLOv8m (Base Paper)", "68.8%", "66.00%", "67.2%"],
        ["Our Solar Model (Validation)", "69.78%", "70.35% (+18.25%)", "69.55% (71.16* best)"],
        ["Our Solar Model (230 Test Set)", "64.39%", "66.87% (+14.77%)", "64.87% (Cracks: 81.1%)"],
    ],
    col_widths=[2.65, 1.0, 1.45, 1.25],
    font_size=10.2,
    highlight_rows={3, 4}
)

add_card(
    s13, 0.55, 3.92, 6.35, 2.90,
    title="What These Proof Graphs Show",
    accent=C_GREEN, bg=C_WHITE, title_size=14.5, body_size=12,
    body_items=[
        ("• Huge Jump in Caught Defects: ", "Our Solar Model catches 70.35% of defects on validation and 66.87% on unseen test photos — beating the base paper's 52.1%."),
        ("• Strongest on Cracks (Most Serious): ", "Catches cracked panels with 88.5% AP@50 on validation and 81.1% recall on the test set."),
        ("• Recall Curve (Top Right): ", "Stays well above the old 52.1% limit across normal confidence settings."),
    ]
)

add_image_fit(s13, os.path.join(PROJECT_ROOT, "runs", "detect", "run_model2_solar", "BoxR_curve.png"), 7.05, 1.22, 5.73, 2.75)
add_image_fit(s13, os.path.join(PROJECT_ROOT, "runs", "detect", "run_model2_solar", "BoxPR_curve.png"), 7.05, 4.10, 5.73, 2.75)


# ==============================================================================
# SLIDE 14: RESULT - VISUAL PROOFS (CONFUSION MATRIX & DETECTIONS)
# ==============================================================================
s14 = prs.slides.add_slide(blank_layout)
add_header(s14, "Visual Proof: Confusion Matrix & Real Solar Panel Detections", "Result & Proof 3", 14)

add_image_fit(s14, os.path.join(PROJECT_ROOT, "runs", "detect", "run_model2_solar", "confusion_matrix_normalized.png"), 0.55, 1.25, 5.65, 4.25)
add_image_fit(s14, os.path.join(PROJECT_ROOT, "runs", "detect", "run_model2_solar", "val_batch0_pred.jpg"), 6.40, 1.25, 6.38, 4.25)

add_card(
    s14, 0.55, 5.68, 5.65, 1.20,
    title="Confusion Matrix (Left)",
    accent=C_BLUE, bg=C_WHITE, title_size=13, body_size=11.5,
    body_items=[
        ("• Clear Accuracy: ", "Cracked = 85%, Bird Drop = 78%, Dust = 69%, Clean = 68%. Almost no cracks are missed (only 2%)."),
    ]
)

add_card(
    s14, 6.40, 5.68, 6.38, 1.20,
    title="Real Predictions on Drone Photos (Right)",
    accent=C_GREEN, bg=C_WHITE, title_size=13, body_size=11.5,
    body_items=[
        ("• Accurate Boxes: ", "Correctly draws tight boxes around cracked panels and dusty surfaces even under glare and tilted angles."),
    ]
)


# ==============================================================================
# SLIDE 15: NEXT REMAINING PART OF PROJECT
# ==============================================================================
s15 = prs.slides.add_slide(blank_layout)
add_header(s15, "Next Steps — Remaining Part of Our Project", "Next Phase", 15)

rem_cards = [
    ("1. Build & Train Model 1 (Lab Micro-Cell Images)", C_BLUE, [
        ("• Goal: ", "Train YOLO11s-PSA+ on the Panel-2 dataset (scratches, broken grids, defaced cells)."),
        ("• Target: ", "Beat the base paper's 87.2% mAP@50 using our high-detail detection layer."),
    ]),
    ("2. Connect Both Models Together", C_GREEN, [
        ("• Goal: ", "Combine the Lab Cell Model and Solar Drone Model in one automatic pipeline."),
        ("• How: ", "The system will check the image color and automatically send it to the right model."),
    ]),
    ("3. Finish Web App & Health Score System", C_AMBER, [
        ("• Goal: ", "Complete the interactive Streamlit web dashboard with photo straightening and glare cleanup."),
        ("• Output: ", "Show panel health score (0–100%), risk level, and downloadable CSV inspection reports."),
    ]),
    ("4. Final Comparison & Project Report", C_PURPLE, [
        ("• Goal: ", "Compare both models side-by-side against all baseline methods from the IEEE base paper."),
        ("• Output: ", "Deploy the web app online and submit the final project report."),
    ]),
]

for (title, col, items), (px, py) in zip(rem_cards, [(0.55, 1.32), (6.78, 1.32), (0.55, 4.20), (6.78, 4.20)]):
    add_card(s15, px, py, 6.0, 2.65, title=title, body_items=items, accent=col, title_size=15, body_size=12.8)

out_path = os.path.join(PROJECT_ROOT, "PV_Defect_Detection_Review1.pptx")
prs.save(out_path)
print(f"Saved updated 15-slide presentation: {out_path} ({os.path.getsize(out_path) / 1024:.1f} KB)")
