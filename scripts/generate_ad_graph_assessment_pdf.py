#!/usr/bin/env python3
"""Page-by-page graph assessment of INSF 4026116 AD cell-model RT-qPCR panels.
Version 2 — pixel-measured fold changes, exhaustive pairwise significance."""

import sys
sys.path.insert(0, "/workspace/scripts")
from ad_panel_data import GENES, DIR_LABEL

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

OUTPUT = "/workspace/output/AD_Three_Models_Graph_Assessment.pdf"

INK = colors.HexColor("#1C2B33")
MUTED = colors.HexColor("#4A5C66")
HEADER_BG = colors.HexColor("#0F3D4C")
LINE = colors.HexColor("#C9D4DA")
ROW_ALT = colors.HexColor("#F5F8F9")
UP_BG = colors.HexColor("#E8F5EE")
DOWN_BG = colors.HexColor("#F8ECEA")
NS_BG = colors.HexColor("#F3F4F6")


def styles():
    s = getSampleStyleSheet()
    s.add(ParagraphStyle(name="CoverTitle", fontName="Helvetica-Bold", fontSize=20,
                         leading=26, textColor=HEADER_BG, alignment=TA_CENTER, spaceAfter=8))
    s.add(ParagraphStyle(name="CoverSub", fontName="Helvetica", fontSize=10.5,
                         leading=14, textColor=MUTED, alignment=TA_CENTER, spaceAfter=5))
    s.add(ParagraphStyle(name="HBanner", fontName="Helvetica-Bold", fontSize=12,
                         leading=15, textColor=colors.white, alignment=TA_LEFT))
    s.add(ParagraphStyle(name="BodyJust", fontName="Helvetica", fontSize=9.2,
                         leading=12.5, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=6))
    s.add(ParagraphStyle(name="GeneHead", fontName="Helvetica-Bold", fontSize=11.5,
                         leading=14, textColor=HEADER_BG, spaceBefore=2, spaceAfter=1))
    s.add(ParagraphStyle(name="GeneSub", fontName="Helvetica-Oblique", fontSize=8.3,
                         leading=10.5, textColor=MUTED, spaceAfter=3))
    s.add(ParagraphStyle(name="ModelLabel", fontName="Helvetica-Bold", fontSize=8.8,
                         leading=11, textColor=INK, spaceBefore=1, spaceAfter=1))
    s.add(ParagraphStyle(name="Cell", fontName="Helvetica", fontSize=8.2,
                         leading=11, textColor=INK, alignment=TA_JUSTIFY))
    s.add(ParagraphStyle(name="Small", fontName="Helvetica", fontSize=8,
                         leading=10.5, textColor=MUTED, alignment=TA_CENTER))
    s.add(ParagraphStyle(name="TH", fontName="Helvetica-Bold", fontSize=7.4,
                         leading=9.4, textColor=colors.white, alignment=TA_CENTER))
    s.add(ParagraphStyle(name="TC", fontName="Helvetica", fontSize=7.2,
                         leading=9.4, textColor=INK, alignment=TA_LEFT))
    s.add(ParagraphStyle(name="TCc", fontName="Helvetica-Bold", fontSize=7.2,
                         leading=9.4, textColor=INK, alignment=TA_CENTER))
    s.add(ParagraphStyle(name="BulletBody", fontName="Helvetica", fontSize=9,
                         leading=12.2, textColor=INK, alignment=TA_JUSTIFY,
                         leftIndent=8, spaceAfter=4))
    return s


def call_colors(call):
    if call == "up":
        return UP_BG
    if call == "down":
        return DOWN_BG
    return NS_BG


def banner(text, color, sty, width):
    t = Table([[Paragraph(text, sty["HBanner"])]], colWidths=[width])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), color),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return t


def model_panel(title, hexcol, bar_names, values, sig, call, sty, width):
    bars_str = " &nbsp;·&nbsp; ".join(
        f"<b>{n}</b> {v:.2f}" for n, v in zip(bar_names, values)
    )
    sig_str = " &nbsp;|&nbsp; ".join(f"{k}: <b>{v}</b>" for k, v in sig.items())
    body = Paragraph(
        f"<b>Bars (fold change):</b> {bars_str}<br/>"
        f"<b>Graph comparisons:</b> {sig_str}<br/>"
        f"<b>Call:</b> {DIR_LABEL[call]}",
        sty["Cell"],
    )
    inner = Table(
        [[Paragraph(f"<font color='{hexcol}'><b>{title}</b></font>", sty["ModelLabel"])], [body]],
        colWidths=[width - 10],
    )
    inner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), call_colors(call)),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return inner


def gene_card(g, sty, width):
    head = Paragraph(f"{g['symbol']} — {g['category']}", sty["GeneHead"])
    sub = Paragraph(
        f"{g['full_name']} &nbsp;·&nbsp; source page {g['page']}", sty["GeneSub"]
    )
    panels = [
        [model_panel("Model 1 — Okadaic acid (OA) vs DMSO  [top-left graph]",
                     "#8B4513", ["DMSO", "OA"], g["oa"], g["sig_oa"], g["call_oa"], sty, width)],
        [Spacer(1, 4)],
        [model_panel("Model 2 — Intracellular CypA (v-CypA) vs Control & pcDNA  [top-right graph]",
                     "#1B4F72", ["Control", "pcDNA", "v-CypA"], g["vc"], g["sig_vc"], g["call_vc"], sty, width)],
        [Spacer(1, 4)],
        [model_panel("Model 3 — Extracellular CypA(WT) vs Control & CypA(R55A)  [bottom graph]",
                     "#0B6E4F", ["Control", "CypA(R55A)", "CypA(WT)"], g["wt"], g["sig_wt"], g["call_wt"], sty, width)],
        [Spacer(1, 4)],
    ]
    cmp = Paragraph(f"<b>Cross-model note:</b> {g['note']}", sty["Cell"])
    cmp_t = Table([[cmp]], colWidths=[width - 10])
    cmp_t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EEF2F5")),
        ("BOX", (0, 0), (-1, -1), 0.6, HEADER_BG),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    card = Table([[head], [sub]] + panels + [[cmp_t]], colWidths=[width])
    card.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.8, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (0, 0), 5),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 6),
    ]))
    return KeepTogether([card, Spacer(1, 10)])


def summary_code(call):
    return {"up": "↑*", "down": "↓*", "up_ns": "↑ns", "down_ns": "↓ns", "flat": "→ns"}[call]


def page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawCentredString(
        A4[0] / 2, 12 * mm,
        f"INSF 4026116 · Three AD cell-model graph assessment (v2, pixel-measured) · Page {canvas.getPageNumber()}",
    )
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(16 * mm, 16 * mm, A4[0] - 16 * mm, 16 * mm)
    canvas.restoreState()


def build():
    sty = styles()
    doc = SimpleDocTemplate(
        OUTPUT, pagesize=A4,
        leftMargin=1.5 * cm, rightMargin=1.5 * cm,
        topMargin=1.4 * cm, bottomMargin=1.9 * cm,
        title="Graph Assessment of Three AD Cell Models — INSF 4026116 (v2)",
        author="INSF Project No. 4026116 analysis",
    )
    W = A4[0] - doc.leftMargin - doc.rightMargin
    story = []

    # ---------- Cover ----------
    story.append(Spacer(1, 0.7 * cm))
    story.append(Paragraph(
        "Page-by-Page Graph Assessment of Three<br/>Alzheimer Disease Cell Models",
        sty["CoverTitle"],
    ))
    story.append(Paragraph(
        "Okadaic acid (OA) &nbsp;·&nbsp; Intracellular CypA (v-CypA) &nbsp;·&nbsp; Extracellular CypA(WT)",
        sty["CoverSub"],
    ))
    story.append(Paragraph(
        "Source: Real-Time PCR Data Analysis — INSF Project No. 4026116 (26 pages, 24 genes)<br/>"
        "Scope: graph panels only — “Statistical Breakdown” tables ignored, as requested",
        sty["Small"],
    ))
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph(
        "<b>Method.</b> Every graph was rendered at high resolution and each bar was "
        "<b>measured by axis-calibrated pixel analysis</b> (bar height normalized to the "
        "first bar = 1.00), rather than estimated by eye. Significance calls "
        "(ns, *, **, ***, ****) were read directly from the glyphs printed above the "
        "comparison brackets on each graph. Values below are therefore accurate to the "
        "rendered bar heights (±~0.03 fold). For each gene the three models are assessed "
        "separately, followed by a cross-model comparison, an integrated discussion, "
        "conclusions, and perspectives.",
        sty["BodyJust"],
    ))
    story.append(Paragraph(
        "<b>Legend:</b> ↑* / ↓* significant up/down; ↑ns / ↓ns non-significant trend; "
        "→ns no change. Panel shading: green = significant up, rose = significant down, "
        "grey = non-significant. Bar values are fold change vs the first bar (= 1.00).",
        sty["BodyJust"],
    ))
    story.append(Spacer(1, 0.2 * cm))

    # ---------- Master matrix ----------
    story.append(banner("Master comparison matrix — 24 genes × 3 AD models (measured fold change + call)",
                        HEADER_BG, sty, W))
    story.append(Spacer(1, 0.2 * cm))

    header = [
        Paragraph("Gene (page)", sty["TH"]),
        Paragraph("OA vs DMSO", sty["TH"]),
        Paragraph("v-CypA vs Ctrl/pcDNA", sty["TH"]),
        Paragraph("CypA(WT) vs Ctrl/R55A", sty["TH"]),
        Paragraph("Cross-model pattern", sty["TH"]),
    ]
    pattern_short = {
        "FUT8": "OA-selective ↑",
        "PPIL2": "CypA-driven ↑ (WT>R55A)",
        "GCNT5": "CypA ↑; OA trend only",
        "GCNT3": "Concordant ↓ (all 3)",
        "GCNT4": "Concordant ↑ (WT>R55A)",
        "HRD1": "Extra-CypA-selective ↑",
        "DERLIN3": "Concordant ↑",
        "MCT4": "Concordant ↑ (WT>R55A)",
        "OS9": "Concordant ↑ (R55A≥WT)",
        "EDEM1": "Concordant ↑ (R55A≥WT)",
        "CAV1": "CypA ↓; OA trend ↓",
        "MMP-2": "Concordant ↑ (WT>R55A)",
        "MMP-9": "Concordant ↑ (WT≫R55A)",
        "P97": "OA & extra-CypA ↓",
        "26SCP": "v-CypA ↑ vs extra ↓",
        "PERK": "OA & v-CypA ↑; extra flat",
        "ATF6": "OA & v-CypA ↑; extra flat",
        "IRE1a": "OA/v-CypA ↑ vs extra ↓",
        "CD147": "OA & v-CypA ↑; extra flat",
        "PPIA": "Concordant ↑",
        "PSEN1": "OA & extra ↓; v trend ↓",
        "MCT1": "Concordant ↑ (R55A>WT)",
        "XTP3": "Concordant ↑ (WT>R55A)",
        "SEL1": "OA-selective ↑",
    }
    data = [header]
    for g in GENES:
        data.append([
            Paragraph(f"<b>{g['symbol']}</b> ({g['page']})", sty["TC"]),
            Paragraph(f"{summary_code(g['call_oa'])} {g['oa'][1]:.2f}", sty["TCc"]),
            Paragraph(f"{summary_code(g['call_vc'])} {g['vc'][2]:.2f}", sty["TCc"]),
            Paragraph(f"{summary_code(g['call_wt'])} {g['wt'][2]:.2f}", sty["TCc"]),
            Paragraph(pattern_short[g["symbol"]], sty["TC"]),
        ])
    col_w = [2.4 * cm, 3.0 * cm, 3.4 * cm, 3.6 * cm, 5.0 * cm]
    scale = W / sum(col_w)
    col_w = [c * scale for c in col_w]
    mat = Table(data, colWidths=col_w, repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), HEADER_BG),
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]
    for i, g in enumerate(GENES, start=1):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (0, i), (-1, i), ROW_ALT))
        cmds.append(("BACKGROUND", (1, i), (1, i), call_colors(g["call_oa"])))
        cmds.append(("BACKGROUND", (2, i), (2, i), call_colors(g["call_vc"])))
        cmds.append(("BACKGROUND", (3, i), (3, i), call_colors(g["call_wt"])))
    mat.setStyle(TableStyle(cmds))
    story.append(mat)
    story.append(Spacer(1, 0.25 * cm))

    # ---------- Tallies ----------
    n_up_oa = sum(1 for g in GENES if g["call_oa"] == "up")
    n_dn_oa = sum(1 for g in GENES if g["call_oa"] == "down")
    n_ns_oa = 24 - n_up_oa - n_dn_oa
    n_up_vc = sum(1 for g in GENES if g["call_vc"] == "up")
    n_dn_vc = sum(1 for g in GENES if g["call_vc"] == "down")
    n_ns_vc = 24 - n_up_vc - n_dn_vc
    n_up_wt = sum(1 for g in GENES if g["call_wt"] == "up")
    n_dn_wt = sum(1 for g in GENES if g["call_wt"] == "down")
    n_ns_wt = 24 - n_up_wt - n_dn_wt
    tally = Table([
        [Paragraph("Model", sty["TH"]), Paragraph("Significant ↑", sty["TH"]),
         Paragraph("Significant ↓", sty["TH"]), Paragraph("ns / trend", sty["TH"])],
        [Paragraph("OA vs DMSO", sty["TC"]), Paragraph(str(n_up_oa), sty["TCc"]),
         Paragraph(str(n_dn_oa), sty["TCc"]), Paragraph(str(n_ns_oa), sty["TCc"])],
        [Paragraph("v-CypA vs controls", sty["TC"]), Paragraph(str(n_up_vc), sty["TCc"]),
         Paragraph(str(n_dn_vc), sty["TCc"]), Paragraph(str(n_ns_vc), sty["TCc"])],
        [Paragraph("CypA(WT) vs controls", sty["TC"]), Paragraph(str(n_up_wt), sty["TCc"]),
         Paragraph(str(n_dn_wt), sty["TCc"]), Paragraph(str(n_ns_wt), sty["TCc"])],
    ], colWidths=[W * 0.4, W * 0.2, W * 0.2, W * 0.2])
    tally.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HEADER_BG),
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(KeepTogether([
        Paragraph("<b>Panel-wide tally of significant graph calls:</b>", sty["BodyJust"]),
        tally,
    ]))
    story.append(PageBreak())

    # ---------- Gene-by-gene ----------
    story.append(banner("Gene-by-gene graph assessments (source pages 3–26)", HEADER_BG, sty, W))
    story.append(Spacer(1, 0.25 * cm))
    for g in GENES:
        story.append(gene_card(g, sty, W))

    # ---------- Discussion ----------
    story.append(PageBreak())
    story.append(banner("Constructive discussion — comparing the three AD models", HEADER_BG, sty, W))
    story.append(Spacer(1, 0.25 * cm))

    story.append(Paragraph("<b>1. What the three models represent</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "<b>Okadaic acid (OA)</b> inhibits PP1/PP2A phosphatases and is a standard model of "
        "AD-like tau hyperphosphorylation with secondary proteotoxic/ER stress. "
        "<b>v-CypA</b> raises intracellular cyclophilin A, probing PPIase-linked folding and "
        "UPS stress from inside the cell. <b>CypA(WT)</b> applies extracellular active CypA "
        "(inactive R55A as specificity control), modeling secreted CypA acting through "
        "surface receptors such as CD147. Comparing the three graphs per gene therefore "
        "asks whether each target is driven by tau/phosphatase stress, intracellular CypA, "
        "extracellular CypA, or a combination.",
        sty["BodyJust"],
    ))

    story.append(Paragraph("<b>2. Concordant responders — the shared AD-model signature</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "• <b>Significantly upregulated in all three models:</b> GCNT4 (2.63/2.89/3.47), "
        "DERLIN3 (3.27/2.63/2.66), MCT4 (3.08/1.63/3.58), OS9 (3.56/2.55/3.32), "
        "EDEM1 (3.88/2.44/2.51), MMP-2 (3.34/1.99/3.89), MMP-9 (2.60/2.06/4.70), "
        "PPIA (3.51/2.17/1.45), MCT1 (3.25/2.34/1.77), XTP3 (3.54/2.49/4.13) "
        "(values = OA / v-CypA / CypA(WT) fold change). This cluster spans O-glycosylation, "
        "ERAD recognition, lactate transport, ECM proteases, and CypA itself — a coherent "
        "stress-remodeling core.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• <b>Concordant repression:</b> GCNT3 is significantly down in all three models "
        "(0.72/0.55/0.50) — the mirror image of GCNT4/5. CAV1 is significantly down in both "
        "CypA models and trends down with OA. The GCNT3↓ vs GCNT4↑ contrast shows AD-like "
        "stress remodels O-glycan branching <i>isoform-selectively</i>, not globally.",
        sty["BulletBody"],
    ))

    story.append(Paragraph("<b>3. Model-selective and divergent genes — the informative exceptions</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "• <b>OA-selective induction:</b> FUT8 (2.85, *) and SEL1 (3.58, *) rise only under "
        "OA; both CypA graphs are ns. Core fucosylation and the SEL1L adaptor are thus "
        "coupled to phosphatase-inhibition/tau-like stress rather than to CypA.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• <b>Extracellular-CypA-selective induction:</b> HRD1 is flat/down (ns) in OA and "
        "v-CypA but strongly induced by CypA(WT) (3.51, ****; WT > R55A **). Surface CypA "
        "signaling uniquely engages this APP-degrading E3 ligase — a potentially protective "
        "arm.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• <b>Intracellular vs extracellular CypA split:</b> PERK (4.40 OA / 3.50 v-CypA), "
        "ATF6 (3.03 / 2.30), IRE1a (3.95 / 3.15), CD147 (6.01 / 4.05) are all induced by OA "
        "and intracellular CypA — but extracellular CypA leaves PERK/ATF6/CD147 flat and "
        "significantly <i>represses</i> IRE1a (0.60, *). 26SCP rises with v-CypA (1.76, **) "
        "yet falls with CypA(WT) (0.45, ***). CypA's subcellular compartment therefore "
        "<i>flips</i> several stress-pathway outputs — the single most important "
        "methodological lesson of this panel.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• <b>Activity dependence (WT vs R55A):</b> WT > R55A for PPIL2, GCNT4, MCT4, "
        "MMP-2, MMP-9, XTP3, HRD1, PPIA — consistent with enzymatic (PPIase-dependent) "
        "CypA–CD147 signaling. In contrast, OS9 and EDEM1 show R55A ≥ WT, and PSEN1/P97 are "
        "repressed equally by both forms — indicating PPIase-independent extracellular "
        "effects (receptor occupancy / indirect stress) for part of the panel.",
        sty["BulletBody"],
    ))

    story.append(Paragraph("<b>4. Pathway-level interpretation</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "<b>Glycosylation:</b> FUT8↑(OA), GCNT4/5↑, GCNT3↓ → remodeling of N-core fucose and "
        "O-glycan branches under AD-like stress, echoing transcriptomic studies that flag "
        "FUT8/GCNT4 as AD-predictive glycosylation genes and FUT8 as a driver of Aβ-induced "
        "microglial activation.",
        sty["BodyJust"],
    ))
    story.append(Paragraph(
        "<b>ERAD/UPS imbalance:</b> recognition arms (OS9, EDEM1, XTP3, DERLIN3) are broadly "
        "induced, but the extractase P97 falls (OA, extra-CypA) and the proteasome readout "
        "26SCP is model-dependent. HRD1 rises only with extracellular CypA while its adaptor "
        "SEL1 rises only with OA — the SEL1L–HRD1 pair is <i>never co-induced in the same "
        "model</i>. Net picture: cells upscale substrate recognition without uniformly "
        "reinforcing extraction/degradation — a recipe for unresolved ER load.",
        sty["BodyJust"],
    ))
    story.append(Paragraph(
        "<b>UPR:</b> PERK/ATF6/IRE1a all rise under OA and intracellular CypA (canonical ER "
        "stress), but extracellular CypA does not reproduce this program (IRE1a even drops). "
        "Secreted CypA therefore signals through a different route than intracellular "
        "proteostasis stress.",
        sty["BodyJust"],
    ))
    story.append(Paragraph(
        "<b>Amyloid/inflammation periphery:</b> CD147↑ (OA, v-CypA), MMP-2/9↑ (all models), "
        "PPIA↑, PSEN1↓ (OA, extra-CypA), CAV1↓, MCT1/4↑ connect γ-secretase regulation, "
        "CypA-receptor biology, ECM/BBB breakdown, membrane microdomain shifts, and "
        "metabolic rewiring into one inflammatory-metabolic module.",
        sty["BodyJust"],
    ))

    story.append(Paragraph("<b>5. Conclusions</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "1. The 24-gene panel resolves into a <b>shared core</b> (GCNT4↑, GCNT3↓, ERAD "
        "lectins↑, MMPs↑, MCTs↑, PPIA↑), <b>OA-biased</b> genes (FUT8, SEL1, strongest UPR, "
        "CD147), and <b>CypA-compartment–specific</b> genes (HRD1 extra-selective↑; "
        "IRE1a/26SCP/PERK/ATF6/CD147 dissociated between v-CypA and CypA(WT)).",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "2. <b>Intracellular and extracellular CypA are not interchangeable AD models</b> at "
        "the transcriptional level; treating them as one “CypA model” would erase opposite, "
        "mechanistically informative behaviors (IRE1a, 26SCP, UPR sensors).",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "3. Graph-level significance supports a coherent biology: AD-like stress activates "
        "glycosylation and ERAD <i>recognition</i>, while MMPs and metabolic transporters "
        "rise; tau-like OA stress is the strongest UPR/FUT8 trigger.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "4. WT-vs-R55A comparisons show <b>both</b> PPIase-dependent (MMPs, HRD1, MCT4, "
        "XTP3, GCNT4, PPIL2) and PPIase-independent (OS9, EDEM1, PSEN1, P97) extracellular "
        "CypA effects — future mechanistic work should not assume activity dependence.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "5. SEL1 (OA↑) and HRD1 (extra-CypA↑) are induced in different models, so the full "
        "SEL1L–HRD1 ERAD axis may not be synchronously activated by any single insult — "
        "relevant when designing ERAD-boosting interventions.",
        sty["BulletBody"],
    ))

    story.append(Paragraph("<b>6. Perspectives</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "• Confirm concordant hits (GCNT4, OS9/EDEM1/XTP3, MMP-9, MCT4) and divergent hubs "
        "(HRD1, IRE1a, 26SCP) at protein level and in functional assays.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• Test whether extracellular CypA→HRD1 induction truly increases APP "
        "ubiquitination/degradation, and whether reduced P97 limits that benefit.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• Use CD147 blockade/knockdown to test dependence of MMP/MCT changes where "
        "WT > R55A.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• Profile O-glycans directly (glycomics) to explain GCNT3↓ vs GCNT4/5↑ — a bridge "
        "from transcript graphs to the AD “sugar code”.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• Because PPIA itself rises under OA, test the feed-forward loop: tau-"
        "phosphorylation stress → endogenous CypA → secretion → CD147 → MMPs.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• Replicates/statistics: fold values here are measured from the rendered bars; "
        "formal p-values live in the (excluded) Statistical Breakdown tables. Any "
        "publication-grade figure should re-derive values from raw Ct data.",
        sty["BulletBody"],
    ))

    story.append(Spacer(1, 0.35 * cm))
    story.append(Paragraph(
        "Method note: “Statistical Breakdown” tables on each source page were ignored as "
        "requested. Bar values were measured from high-resolution renders of the graphs "
        "(axis-calibrated, control-normalized), and significance calls were read from the "
        "star/ns glyphs printed on the graphs.",
        sty["Small"],
    ))

    doc.build(story, onFirstPage=page_number, onLaterPages=page_number)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    build()
