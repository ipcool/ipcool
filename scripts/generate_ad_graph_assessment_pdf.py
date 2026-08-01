#!/usr/bin/env python3
"""Page-by-page graph assessment of INSF 4026116 AD cell-model RT-qPCR panels."""

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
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
OA_C = colors.HexColor("#8B4513")
VC_C = colors.HexColor("#1B4F72")
EX_C = colors.HexColor("#0B6E4F")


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
                         leading=14, textColor=HEADER_BG, spaceBefore=2, spaceAfter=2))
    s.add(ParagraphStyle(name="ModelLabel", fontName="Helvetica-Bold", fontSize=8.8,
                         leading=11, textColor=INK, spaceBefore=1, spaceAfter=1))
    s.add(ParagraphStyle(name="Cell", fontName="Helvetica", fontSize=8.2,
                         leading=11, textColor=INK, alignment=TA_JUSTIFY))
    s.add(ParagraphStyle(name="Small", fontName="Helvetica", fontSize=8,
                         leading=10.5, textColor=MUTED, alignment=TA_CENTER))
    s.add(ParagraphStyle(name="TH", fontName="Helvetica-Bold", fontSize=7.5,
                         leading=9.5, textColor=colors.white, alignment=TA_CENTER))
    s.add(ParagraphStyle(name="TC", fontName="Helvetica", fontSize=7.2,
                         leading=9.5, textColor=INK, alignment=TA_LEFT))
    s.add(ParagraphStyle(name="TCc", fontName="Helvetica-Bold", fontSize=7.2,
                         leading=9.5, textColor=INK, alignment=TA_CENTER))
    s.add(ParagraphStyle(name="BulletBody", fontName="Helvetica", fontSize=9,
                         leading=12.2, textColor=INK, alignment=TA_JUSTIFY,
                         leftIndent=8, spaceAfter=4))
    return s


# Assessment data derived from visual reading of bar graphs (stars/ns + bar direction).
# Approximate fold changes are from bar heights relative to control=1.0.
GENES = [
    {
        "symbol": "FUT8",
        "page": 3,
        "category": "Glycosylation (core fucosylation)",
        "oa": {
            "dir": "up", "sig": True, "fold": "~2.8", "stars": "*",
            "text": "OA bar markedly higher than DMSO (~2.8-fold). Asterisk indicates significant upregulation of FUT8 by okadaic acid versus DMSO.",
        },
        "vcypa": {
            "dir": "up_ns", "sig": False, "fold": "~1.55", "stars": "ns",
            "text": "V-CypA bar (~1.55) is numerically above Control and pcDNA (~0.9–1.0), but all brackets are ns. No significant change vs either control.",
        },
        "cypawt": {
            "dir": "up_ns", "sig": False, "fold": "~3.1", "stars": "ns",
            "text": "CypA(WT) (~3.1) and CypA(R55A) (~1.8) trend above Control, yet all pairwise comparisons are ns. No significant extracellular CypA effect.",
        },
        "compare": "Only the OA (tau-hyperphosphorylation) model significantly induces FUT8. Intracellular and extracellular CypA models show upward trends without significance. FUT8 is preferentially OA-responsive among the three models.",
    },
    {
        "symbol": "PPIL2",
        "page": 4,
        "category": "UPS / cyclophilin-related PPIase",
        "oa": {
            "dir": "up_ns", "sig": False, "fold": "~2.7", "stars": "ns",
            "text": "OA (~2.7) trends higher than DMSO (1.0) but is marked ns — large variance prevents significance despite clear upward trend.",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~3.1", "stars": "***",
            "text": "V-CypA (~3.1) is strongly upregulated versus Control and pcDNA (both ***). Empty vector equals Control (ns).",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~3.0", "stars": "**** / ***",
            "text": "Both R55A (~2.6) and WT (~3.0) elevate PPIL2 vs Control (****). WT exceeds inactive R55A (***), supporting PPIase-activity dependence.",
        },
        "compare": "PPIL2 is a CypA-axis gene: robust induction by intracellular and extracellular CypA, with WT > R55A. OA only trends upward (ns). CypA models dominate over OA for this UPS-linked target.",
    },
    {
        "symbol": "GCNT5",
        "page": 5,
        "category": "O-glycan branching (I-branching)",
        "oa": {
            "dir": "up_ns", "sig": False, "fold": "~2.25", "stars": "ns",
            "text": "OA (~2.25) trends above DMSO but ns.",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.6", "stars": "*",
            "text": "V-CypA (~2.6) significantly up vs Control and p-CDNA (* each); empty vector ns vs Control.",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~1.55", "stars": "*",
            "text": "Both R55A (~1.8) and WT (~1.55) up vs Control (*). WT vs R55A is ns — induction not strictly activity-specific.",
        },
        "compare": "GCNT5 rises in all three models, but significance is confined to CypA contexts. Intracellular v-CypA gives the strongest significant induction; OA remains a non-significant trend.",
    },
    {
        "symbol": "GCNT3",
        "page": 6,
        "category": "O-glycan branching (core 2/4)",
        "oa": {
            "dir": "down", "sig": True, "fold": "~0.72", "stars": "***",
            "text": "OA significantly suppresses GCNT3 (~0.72 vs DMSO 1.0; ***).",
        },
        "vcypa": {
            "dir": "down", "sig": True, "fold": "~0.55", "stars": "*",
            "text": "V-CypA (~0.55) significantly down vs Control and pcDNA (*). Empty vector unchanged.",
        },
        "cypawt": {
            "dir": "down", "sig": True, "fold": "~0.49", "stars": "**",
            "text": "R55A (~0.62) and WT (~0.49) both down vs Control (**). WT vs R55A ns — shared suppression by extracellular CypA forms.",
        },
        "compare": "Unlike GCNT4/5, GCNT3 is consistently downregulated across OA, v-CypA, and CypA(WT). Concordant repression suggests GCNT3 is a shared negative responder in all three AD models.",
    },
    {
        "symbol": "GCNT4",
        "page": 7,
        "category": "O-glycan branching (AD-predictive marker)",
        "oa": {
            "dir": "up", "sig": True, "fold": "~2.7", "stars": "**",
            "text": "OA significantly induces GCNT4 (~2.7; ** vs DMSO).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.9", "stars": "***",
            "text": "V-CypA (~2.9) strongly up vs Control and p-cDNA (***). Empty vector ns.",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~3.5", "stars": "** / *",
            "text": "R55A (~2.3) and WT (~3.5) up vs Control (**). WT significantly exceeds R55A (*), indicating activity-enhanced induction.",
        },
        "compare": "GCNT4 is one of the most consistent upregulated genes across all three AD models, with extracellular CypA(WT) giving the highest fold change and activity dependence (WT > R55A).",
    },
    {
        "symbol": "HRD1",
        "page": 8,
        "category": "ERAD E3 ligase (APP clearance)",
        "oa": {
            "dir": "down_ns", "sig": False, "fold": "~0.8", "stars": "ns",
            "text": "Mild decrease under OA (~0.8) vs DMSO; ns.",
        },
        "vcypa": {
            "dir": "down_ns", "sig": False, "fold": "~0.65", "stars": "ns",
            "text": "Downward trend Control → pcDNA → V-CypA (~0.65), but all comparisons ns.",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~3.5", "stars": "**** / **",
            "text": "Strong induction: R55A (~2.2, **) and WT (~3.5, ****) vs Control; WT > R55A (**). Extracellular active CypA selectively upregulates HRD1.",
        },
        "compare": "HRD1 shows model divergence: OA and v-CypA leave it unchanged/slightly down (ns), whereas extracellular CypA(WT) strongly induces it in an activity-dependent manner. Suggests surface CypA signaling uniquely engages this APP-clearing E3 ligase.",
    },
    {
        "symbol": "DERLIN3",
        "page": 9,
        "category": "ERAD retrotranslocation",
        "oa": {
            "dir": "up", "sig": True, "fold": "~3.3", "stars": "*",
            "text": "OA significantly elevates DERLIN3 (~3.3; * vs DMSO).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.6", "stars": "*",
            "text": "V-CypA (~2.6) up vs Control and pcDNA (*). Empty vector slightly lower but ns vs Control.",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~2.6", "stars": "*",
            "text": "R55A (~3.3) and WT (~2.6) both up vs Control (*); WT vs R55A ns.",
        },
        "compare": "DERLIN3 is concordantly upregulated in all three models. Magnitude is highest with OA and R55A; active vs inactive extracellular CypA are not distinguishable.",
    },
    {
        "symbol": "MCT4",
        "page": 10,
        "category": "Monocarboxylate transport (glycolytic export)",
        "oa": {
            "dir": "up", "sig": True, "fold": "~3.1", "stars": "*",
            "text": "OA significantly induces MCT4 (~3.1; *).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~1.65", "stars": "*",
            "text": "V-CypA (~1.65) significantly up vs Control and pcDNA (*); modest but significant.",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~3.5", "stars": "*** / **",
            "text": "R55A (~2.5, **) and WT (~3.5, ***) up vs Control; WT > R55A (**) — activity-dependent metabolic rewiring.",
        },
        "compare": "MCT4 rises in all models; strongest with extracellular CypA(WT) and OA. Intracellular v-CypA gives a smaller but significant lift. Supports glycolytic/lactate-export remodeling as a shared AD-model feature.",
    },
    {
        "symbol": "OS9",
        "page": 11,
        "category": "ERAD lectin (glycoprotein triage)",
        "oa": {
            "dir": "up", "sig": True, "fold": "~3.5", "stars": "**",
            "text": "OA strongly induces OS9 (~3.5; **).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.5", "stars": "**",
            "text": "V-CypA (~2.5) up vs Control and pcDNA (**).",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~3.3", "stars": "*** / *",
            "text": "R55A (~4.0) and WT (~3.3) up vs Control (***); R55A significantly exceeds WT (*).",
        },
        "compare": "OS9 is robustly upregulated across all three AD models — a hallmark of heightened ERAD substrate recognition. Extracellular R55A unexpectedly exceeds WT, hinting at PPIase-independent or compensatory lectin induction.",
    },
    {
        "symbol": "EDEM1",
        "page": 12,
        "category": "ERAD mannose trimming / UPR effector",
        "oa": {
            "dir": "up", "sig": True, "fold": "~3.9", "stars": "*",
            "text": "OA induces EDEM1 strongly (~3.9; *).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.4", "stars": "**",
            "text": "V-CypA (~2.4) up vs Control and pcDNA (**).",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~2.5", "stars": "*** / **",
            "text": "R55A (~3.7, ****) and WT (~2.5, ***) up vs Control; R55A > WT (**).",
        },
        "compare": "Like OS9, EDEM1 is induced in all three models, strongest under OA. Parallel OS9/EDEM1 induction indicates broad ERAD glycoprotein-QC activation. Again R55A ≥ WT for extracellular treatment.",
    },
    {
        "symbol": "CAV1",
        "page": 13,
        "category": "Caveolae / membrane microdomains",
        "oa": {
            "dir": "down_ns", "sig": False, "fold": "~0.6", "stars": "ns",
            "text": "OA lowers CAV1 (~0.6) vs DMSO but ns.",
        },
        "vcypa": {
            "dir": "down", "sig": True, "fold": "~0.55", "stars": "*",
            "text": "V-CypA (~0.55) significantly down vs Control (*); pcDNA vs Control and pcDNA vs v-CypA are ns.",
        },
        "cypawt": {
            "dir": "down", "sig": True, "fold": "~0.7", "stars": "*** / **",
            "text": "R55A (~0.48, ****) and WT (~0.7, ***) down vs Control; WT higher than R55A (**) — both suppress, inactive more strongly.",
        },
        "compare": "CAV1 trends down in all models; significant in both CypA models. Reduced caveolin may reposition APP/receptor trafficking. OA suppression does not reach significance.",
    },
    {
        "symbol": "MMP-2",
        "page": 14,
        "category": "ECM remodeling / gelatinase A",
        "oa": {
            "dir": "up", "sig": True, "fold": "~3.3", "stars": "*",
            "text": "OA significantly induces MMP-2 (~3.3; *).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.0", "stars": "**",
            "text": "V-CypA (~2.0) up vs Control and pcDNA (**).",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~4.0", "stars": "**",
            "text": "R55A (~2.1, *) and WT (~4.0, **) up vs Control; WT > R55A (**) — classic CypA–MMP axis with activity dependence.",
        },
        "compare": "MMP-2 is concordantly upregulated in all three models; strongest with extracellular CypA(WT). Supports inflammatory ECM remodeling as a shared AD-model output, amplified by active CypA–CD147 signaling.",
    },
    {
        "symbol": "MMP-9",
        "page": 15,
        "category": "ECM remodeling / gelatinase B",
        "oa": {
            "dir": "up", "sig": True, "fold": "~2.6", "stars": "**",
            "text": "OA significantly induces MMP-9 (~2.6; **).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.05", "stars": "**",
            "text": "V-CypA (~2.05) up vs Control and pcDNA (**).",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~4.6", "stars": "****",
            "text": "R55A (~3.0) and WT (~4.6) both strongly up vs Control (****); WT > R55A (****). Largest MMP induction among models.",
        },
        "compare": "MMP-9 mirrors MMP-2 but with even stronger extracellular CypA(WT) induction (~4.6-fold). Concordant MMP-2/9 upregulation across models indicates a coordinated ECM/BBB-remodeling program.",
    },
    {
        "symbol": "P97",
        "page": 16,
        "category": "ERAD extractase (VCP)",
        "oa": {
            "dir": "down", "sig": True, "fold": "~0.45", "stars": "*",
            "text": "OA significantly reduces P97 (~0.45; *).",
        },
        "vcypa": {
            "dir": "down_ns", "sig": False, "fold": "~0.6", "stars": "ns",
            "text": "Downward trend to ~0.6 with V-CypA, but all brackets ns.",
        },
        "cypawt": {
            "dir": "down", "sig": True, "fold": "~0.45", "stars": "**",
            "text": "R55A (~0.4) and WT (~0.45) both down vs Control (**); WT vs R55A ns.",
        },
        "compare": "P97 is suppressed by OA and extracellular CypA (significant), with a non-significant downward trend for v-CypA. Reduced extractase capacity alongside induced OS9/EDEM1 suggests an ERAD imbalance (more recognition, less extraction).",
    },
    {
        "symbol": "26SCP",
        "page": 17,
        "category": "26S proteasome / UPS effector",
        "oa": {
            "dir": "up_ns", "sig": False, "fold": "~1.55", "stars": "ns",
            "text": "OA (~1.55) trends up vs DMSO; ns.",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~1.75", "stars": "**",
            "text": "V-CypA (~1.75) significantly up vs Control and pcDNA (**).",
        },
        "cypawt": {
            "dir": "down", "sig": True, "fold": "~0.45", "stars": "*** / **",
            "text": "R55A (~0.72, **) and WT (~0.45, ***) down vs Control; WT < R55A (**). Opposite direction vs intracellular CypA.",
        },
        "compare": "Striking model split: intracellular v-CypA induces 26SCP, while extracellular CypA(WT) represses it. OA only trends up (ns). Compartment of CypA (intra vs extra) dictates proteasome-related transcription.",
    },
    {
        "symbol": "PERK",
        "page": 18,
        "category": "UPR sensor (EIF2AK3)",
        "oa": {
            "dir": "up", "sig": True, "fold": "~4.4", "stars": "**",
            "text": "OA strongly induces PERK (~4.4; **).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~3.5", "stars": "*",
            "text": "V-CypA (~3.5) up vs Control and pcDNA (*).",
        },
        "cypawt": {
            "dir": "flat", "sig": False, "fold": "~1.2", "stars": "ns",
            "text": "R55A and WT remain near Control (~1.1–1.2); all ns.",
        },
        "compare": "PERK (and broader UPR) is engaged by OA and intracellular CypA, not by extracellular CypA(WT). Intracellular proteotoxic/ER stress drives PERK; surface CypA signaling does not.",
    },
    {
        "symbol": "ATF6",
        "page": 19,
        "category": "UPR sensor / ERAD inducer",
        "oa": {
            "dir": "up", "sig": True, "fold": "~3.0", "stars": "*",
            "text": "OA induces ATF6 (~3.0; *).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.3", "stars": "*",
            "text": "V-CypA (~2.3) up vs Control and pcDNA (*).",
        },
        "cypawt": {
            "dir": "down_ns", "sig": False, "fold": "~0.65", "stars": "ns",
            "text": "Slight downward trend (R55A ~0.85, WT ~0.65); all ns.",
        },
        "compare": "ATF6 mirrors PERK: induced by OA and v-CypA, unaffected by extracellular CypA. Supports intracellular-stress specificity of UPR-sensor transcription.",
    },
    {
        "symbol": "IRE1a",
        "page": 20,
        "category": "UPR sensor (ERN1)",
        "oa": {
            "dir": "up", "sig": True, "fold": "~4.0", "stars": "**",
            "text": "OA strongly induces IRE1a (~4.0; **).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~3.1", "stars": "****",
            "text": "V-CypA (~3.1) highly significantly up vs Control and pcDNA (****).",
        },
        "cypawt": {
            "dir": "down", "sig": True, "fold": "~0.6", "stars": "*",
            "text": "WT (~0.6) significantly down vs Control (*); R55A near Control (ns); R55A vs WT ns.",
        },
        "compare": "IRE1a shows the sharpest UPR model contrast: strong induction by OA and v-CypA, but significant repression by extracellular CypA(WT). Direction of UPR-sensor change depends on CypA compartment.",
    },
    {
        "symbol": "CD147",
        "page": 21,
        "category": "γ-secretase regulator / CypA receptor / MMP inducer",
        "oa": {
            "dir": "up", "sig": True, "fold": "~6.0", "stars": "**",
            "text": "OA massively induces CD147 (~6-fold; **) — largest OA response in the panel.",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~4.0", "stars": "**",
            "text": "V-CypA (~4.0) strongly up vs Control and pcDNA (**).",
        },
        "cypawt": {
            "dir": "flat", "sig": False, "fold": "~1.2", "stars": "ns",
            "text": "WT (~1.2) ns vs Control; R55A (~1.8) significant vs Control (*); WT vs R55A ns.",
        },
        "compare": "CD147 is strongly induced by OA and intracellular CypA, but not by extracellular CypA(WT). Receptor upregulation under intracellular stress may prime cells for subsequent CypA–CD147–MMP signaling.",
    },
    {
        "symbol": "PPIA",
        "page": 22,
        "category": "Cyclophilin A (CypA) itself",
        "oa": {
            "dir": "up", "sig": True, "fold": "~3.5", "stars": "**",
            "text": "OA significantly induces PPIA/CypA (~3.5; **).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.2", "stars": "* / **",
            "text": "V-CypA (~2.2) up vs Control (*) and pcDNA (**) — expected from overexpression, confirming transfection efficacy at transcript level.",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~1.5", "stars": "*",
            "text": "WT (~1.5) up vs Control and R55A (*); R55A ≈ Control (ns). Extracellular active CypA feeds back to raise endogenous PPIA mRNA.",
        },
        "compare": "PPIA rises in all three models. OA and v-CypA give larger fold changes; extracellular WT produces a milder but activity-dependent increase. Positions CypA as both an upstream driver and a stress-induced readout.",
    },
    {
        "symbol": "PSEN1",
        "page": 23,
        "category": "γ-secretase catalytic subunit",
        "oa": {
            "dir": "down", "sig": True, "fold": "~0.35", "stars": "*",
            "text": "OA significantly represses PSEN1 (~0.35; *).",
        },
        "vcypa": {
            "dir": "down_ns", "sig": False, "fold": "~0.5", "stars": "ns",
            "text": "Downward trend (~0.5) with V-CypA; all comparisons ns.",
        },
        "cypawt": {
            "dir": "down", "sig": True, "fold": "~0.35", "stars": "*",
            "text": "R55A and WT both ~0.35 vs Control (*); WT vs R55A ns — PPIase-independent repression.",
        },
        "compare": "PSEN1 is downregulated by OA and extracellular CypA; v-CypA only trends down. Reduced PSEN1 transcription may alter APP processing stoichiometry under these AD-like stresses.",
    },
    {
        "symbol": "MCT1",
        "page": 24,
        "category": "Monocarboxylate transport (uptake/shuttle)",
        "oa": {
            "dir": "up", "sig": True, "fold": "~3.25", "stars": "*",
            "text": "OA induces MCT1 (~3.25; *).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.3", "stars": "**",
            "text": "V-CypA (~2.3) up vs Control and pcDNA (**).",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~1.8", "stars": "**",
            "text": "R55A (~2.5) and WT (~1.8) up vs Control (**); R55A > WT (**).",
        },
        "compare": "MCT1 is upregulated in all three models (like MCT4), indicating metabolic transporter remodeling. OA and v-CypA give larger effects; extracellular R55A exceeds WT.",
    },
    {
        "symbol": "XTP3",
        "page": 25,
        "category": "ERAD lectin (XTP3-B / ERLEC1)",
        "oa": {
            "dir": "up", "sig": True, "fold": "~3.5", "stars": "*",
            "text": "OA induces XTP3 (~3.5; *).",
        },
        "vcypa": {
            "dir": "up", "sig": True, "fold": "~2.5", "stars": "*",
            "text": "V-CypA (~2.5) up vs Control and pcDNA (*).",
        },
        "cypawt": {
            "dir": "up", "sig": True, "fold": "~4.1", "stars": "*** / **",
            "text": "R55A (~2.6, **) and WT (~4.1, ***) up vs Control; WT > R55A (**) — activity-enhanced lectin induction.",
        },
        "compare": "XTP3 joins OS9/EDEM1 as a concordantly induced ERAD lectin across all models, with strongest and activity-dependent induction by extracellular CypA(WT).",
    },
    {
        "symbol": "SEL1",
        "page": 26,
        "category": "ERAD adaptor (SEL1L–HRD1 complex)",
        "oa": {
            "dir": "up", "sig": True, "fold": "~3.5", "stars": "*",
            "text": "OA significantly induces SEL1 (~3.5; *).",
        },
        "vcypa": {
            "dir": "flat", "sig": False, "fold": "~0.8", "stars": "ns",
            "text": "V-CypA (~0.8) near Control/pcDNA; all ns.",
        },
        "cypawt": {
            "dir": "flat", "sig": False, "fold": "~0.8", "stars": "ns / *",
            "text": "WT (~0.8) ns vs Control; R55A (~0.4) down vs Control (**); WT > R55A (*). Active CypA does not significantly change SEL1 vs untreated Control.",
        },
        "compare": "SEL1 is primarily an OA-responsive ERAD adaptor (up). Intracellular CypA does not change it; extracellular WT is ns vs Control while R55A suppresses. Contrasts with HRD1, which extracellular WT strongly induces.",
    },
]


def dir_label(d):
    return {
        "up": "↑ UP (sig)",
        "down": "↓ DOWN (sig)",
        "up_ns": "↑ trend (ns)",
        "down_ns": "↓ trend (ns)",
        "flat": "→ no change (ns)",
    }.get(d, d)


def dir_color(d):
    if d == "up":
        return UP_BG
    if d == "down":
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


def gene_card(g, sty, width):
    blocks = []
    head = Paragraph(
        f"{g['symbol']}  ·  source page {g['page']}  ·  {g['category']}",
        sty["GeneHead"],
    )
    # three model mini-tables
    rows = []
    for label, key, hexcol in [
        ("1. OA model — Okadaic acid vs DMSO", "oa", "#8B4513"),
        ("2. Intracellular CypA — v-CypA vs Control & pcDNA", "vcypa", "#1B4F72"),
        ("3. Extracellular CypA — CypA(WT) vs Control & CypA(R55A)", "cypawt", "#0B6E4F"),
    ]:
        m = g[key]
        title = Paragraph(f"<font color='{hexcol}'><b>{label}</b></font>", sty["ModelLabel"])
        body = Paragraph(
            f"<b>Call:</b> {dir_label(m['dir'])} &nbsp;|&nbsp; <b>≈fold:</b> {m['fold']} "
            f"&nbsp;|&nbsp; <b>graph stars:</b> {m['stars']}<br/>{m['text']}",
            sty["Cell"],
        )
        inner = Table([[title], [body]], colWidths=[width - 10])
        inner.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), dir_color(m["dir"])),
            ("BOX", (0, 0), (-1, -1), 0.5, LINE),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]))
        rows.append([inner])
        rows.append([Spacer(1, 4)])

    cmp = Paragraph(f"<b>Cross-model comparison:</b> {g['compare']}", sty["Cell"])
    cmp_t = Table([[cmp]], colWidths=[width - 10])
    cmp_t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EEF2F5")),
        ("BOX", (0, 0), (-1, -1), 0.6, HEADER_BG),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))

    card_content = [[head]] + rows + [[cmp_t]]
    card = Table(card_content, colWidths=[width])
    card.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 0.8, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (0, 0), 4),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 6),
    ]))
    return KeepTogether([card, Spacer(1, 10)])


def summary_code(d):
    return {
        "up": "↑*",
        "down": "↓*",
        "up_ns": "↑ns",
        "down_ns": "↓ns",
        "flat": "→ns",
    }.get(d, "?")


def page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawCentredString(
        A4[0] / 2, 12 * mm,
        f"INSF 4026116  ·  Three AD cell-model graph assessment  ·  Page {canvas.getPageNumber()}",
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
        title="Graph Assessment of Three AD Cell Models — INSF 4026116",
        author="INSF Project No. 4026116 analysis",
    )
    W = A4[0] - doc.leftMargin - doc.rightMargin
    story = []

    # ----- Cover -----
    story.append(Spacer(1, 0.8 * cm))
    story.append(Paragraph(
        "Page-by-Page Graph Assessment of Three<br/>Alzheimer Disease Cell Models",
        sty["CoverTitle"],
    ))
    story.append(Paragraph(
        "Okadaic acid (OA) &nbsp;·&nbsp; Intracellular CypA (v-CypA) &nbsp;·&nbsp; Extracellular CypA(WT)",
        sty["CoverSub"],
    ))
    story.append(Paragraph(
        "Source: Real-Time PCR Data Analysis — INSF Project No. 4026116<br/>"
        "Scope: graph panels only (Statistical Breakdown tables ignored)",
        sty["Small"],
    ))
    story.append(Spacer(1, 0.35 * cm))
    story.append(Paragraph(
        "Each source page reports one target gene as three bar graphs of relative "
        "expression (fold change). Assessments below read bar direction and graph "
        "significance marks (*, **, ***, ****, or ns) for: "
        "(1) OA vs DMSO; "
        "(2) v-CypA vs Control and empty vector (pcDNA); "
        "(3) CypA(WT) vs Control and inactive CypA(R55A). "
        "Approximate fold values are visual estimates from bar heights (Control/DMSO = 1.0). "
        "A master comparison matrix, constructive discussion, and perspectives follow "
        "the gene-by-gene section.",
        sty["BodyJust"],
    ))

    legend = (
        "<b>Legend:</b> ↑* / ↓* = significant up/down on the graph; "
        "↑ns / ↓ns = directional trend without significance; "
        "→ns = no meaningful change (ns). "
        "Green panels = significant upregulation; rose = significant downregulation; "
        "grey = non-significant."
    )
    story.append(Paragraph(legend, sty["BodyJust"]))
    story.append(Spacer(1, 0.25 * cm))

    # ----- Master matrix -----
    story.append(banner("Master comparison matrix — all 24 genes × 3 AD models", HEADER_BG, sty, W))
    story.append(Spacer(1, 0.2 * cm))

    header = [
        Paragraph("Gene", sty["TH"]),
        Paragraph("OA vs DMSO", sty["TH"]),
        Paragraph("v-CypA vs Ctrl/pcDNA", sty["TH"]),
        Paragraph("CypA(WT) vs Ctrl/R55A", sty["TH"]),
        Paragraph("Cross-model pattern", sty["TH"]),
    ]
    data = [header]
    pattern_short = {
        "FUT8": "OA-selective ↑",
        "PPIL2": "CypA-driven ↑ (WT>R55A)",
        "GCNT5": "CypA ↑; OA trend",
        "GCNT3": "Concordant ↓ all models",
        "GCNT4": "Concordant ↑ all models",
        "HRD1": "Extra-CypA-selective ↑",
        "DERLIN3": "Concordant ↑",
        "MCT4": "Concordant ↑; WT>R55A",
        "OS9": "Concordant ↑ (R55A≥WT)",
        "EDEM1": "Concordant ↑ (R55A≥WT)",
        "CAV1": "CypA ↓; OA trend ↓",
        "MMP-2": "Concordant ↑; WT>R55A",
        "MMP-9": "Concordant ↑; WT≫R55A",
        "P97": "OA & extra-CypA ↓",
        "26SCP": "v-CypA ↑ vs extra ↓",
        "PERK": "OA & v-CypA ↑; extra flat",
        "ATF6": "OA & v-CypA ↑; extra flat",
        "IRE1a": "OA/v-CypA ↑ vs extra ↓",
        "CD147": "OA & v-CypA ↑; extra flat",
        "PPIA": "Concordant ↑",
        "PSEN1": "OA & extra ↓; v trend",
        "MCT1": "Concordant ↑",
        "XTP3": "Concordant ↑; WT>R55A",
        "SEL1": "OA-selective ↑",
    }
    for g in GENES:
        data.append([
            Paragraph(f"<b>{g['symbol']}</b>", sty["TC"]),
            Paragraph(f"{summary_code(g['oa']['dir'])} {g['oa']['fold']}", sty["TCc"]),
            Paragraph(f"{summary_code(g['vcypa']['dir'])} {g['vcypa']['fold']}", sty["TCc"]),
            Paragraph(f"{summary_code(g['cypawt']['dir'])} {g['cypawt']['fold']}", sty["TCc"]),
            Paragraph(pattern_short[g["symbol"]], sty["TC"]),
        ])

    col_w = [2.0 * cm, 3.0 * cm, 3.4 * cm, 3.6 * cm, 5.3 * cm]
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
        cmds.append(("BACKGROUND", (1, i), (1, i), dir_color(g["oa"]["dir"])))
        cmds.append(("BACKGROUND", (2, i), (2, i), dir_color(g["vcypa"]["dir"])))
        cmds.append(("BACKGROUND", (3, i), (3, i), dir_color(g["cypawt"]["dir"])))
    mat.setStyle(TableStyle(cmds))
    story.append(mat)
    story.append(PageBreak())

    # ----- Gene-by-gene -----
    story.append(banner("Gene-by-gene graph assessments (pages 3–26)", HEADER_BG, sty, W))
    story.append(Spacer(1, 0.25 * cm))
    for g in GENES:
        story.append(gene_card(g, sty, W))

    # ----- Discussion -----
    story.append(PageBreak())
    story.append(banner("Constructive discussion — comparing the three AD models", HEADER_BG, sty, W))
    story.append(Spacer(1, 0.25 * cm))

    story.append(Paragraph("<b>1. What the three models represent</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "<b>Okadaic acid (OA)</b> inhibits protein phosphatases PP1/PP2A and is widely used "
        "to generate AD-like tau hyperphosphorylation, cytoskeletal stress, and secondary "
        "proteotoxic pressure. <b>v-CypA</b> raises intracellular cyclophilin A, probing "
        "PPIase-linked folding/UPS stress from inside the cell. <b>CypA(WT)</b> applies "
        "extracellular active CypA (with catalytically inactive R55A as specificity control), "
        "modeling secreted CypA acting via surface partners such as CD147. Reading the three "
        "graphs together therefore asks whether each target is driven by tau/phosphatase "
        "stress, intracellular CypA, extracellular CypA, or a combination.",
        sty["BodyJust"],
    ))

    story.append(Paragraph("<b>2. Concordant responders (shared AD-model signature)</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "Several genes move in the same direction in all three models, defining a core "
        "signature of this experimental series:",
        sty["BodyJust"],
    ))
    story.append(Paragraph(
        "• <b>Upregulated across models:</b> GCNT4, DERLIN3, MCT4, OS9, EDEM1, MMP-2, MMP-9, "
        "PPIA, MCT1, XTP3 (with GCNT5 also trending/up in CypA models). This cluster spans "
        "O-glycosylation (GCNT4), ERAD recognition (OS9, EDEM1, XTP3, DERLIN3), lactate "
        "transport (MCT1/4), ECM proteases (MMP-2/9), and CypA itself (PPIA).",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• <b>Downregulated across models:</b> GCNT3 is the clearest shared repressor. CAV1 "
        "and P97 also trend down, with significance mainly in CypA and/or OA contexts. "
        "Opposite GCNT3 vs GCNT4/5 behavior implies isoform-selective O-glycan remodeling "
        "rather than a global glycosyltransferase shutdown.",
        sty["BulletBody"],
    ))

    story.append(Paragraph("<b>3. Model-selective and divergent genes</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "• <b>OA-selective induction:</b> FUT8 and SEL1 are significantly up only under OA "
        "(CypA graphs ns or flat). Core fucosylation (FUT8) and the SEL1L adaptor thus appear "
        "more coupled to phosphatase-inhibition/tau-like stress than to CypA alone.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• <b>Extracellular CypA-selective induction:</b> HRD1 is unchanged (ns down-trend) "
        "in OA and v-CypA but strongly induced by CypA(WT), with WT > R55A. Surface CypA "
        "signaling uniquely engages this APP-targeting ERAD E3 ligase.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• <b>Intracellular vs extracellular CypA split:</b> UPR sensors PERK, ATF6, and "
        "IRE1a (plus CD147) are induced by OA and v-CypA, but extracellular CypA leaves "
        "PERK/ATF6/CD147 flat and significantly lowers IRE1a. 26SCP rises with v-CypA yet "
        "falls with CypA(WT). Compartment of CypA therefore flips several stress-pathway "
        "outputs — a central experimental insight of the panel.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• <b>Activity dependence (WT vs R55A):</b> Clear WT > R55A upregulation for PPIL2, "
        "GCNT4, MCT4, MMP-2, MMP-9, XTP3, HRD1, and PPIA supports PPIase-activity–dependent "
        "extracellular signaling (fit with CypA–CD147–MMP biology). By contrast, OS9 and "
        "EDEM1 (and MCT1) show R55A ≥ WT, and PSEN1/P97 fall equally with both forms — "
        "indicating mixed activity-dependent and -independent extracellular effects.",
        sty["BulletBody"],
    ))

    story.append(Paragraph("<b>4. Pathway-level interpretation</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "<b>Glycosylation:</b> FUT8 (OA↑), GCNT4/5 (↑), and GCNT3 (↓) together indicate "
        "remodeling of N-core fucose and O-branching under AD-like stress — consistent with "
        "glycans as AD-predictive features (e.g., GCNT4/FUT8 in prior transcriptomic work) "
        "and with FUT8’s reported role in Aβ-driven microglial activation.",
        sty["BodyJust"],
    ))
    story.append(Paragraph(
        "<b>ERAD/UPS imbalance:</b> Recognition/retrotranslocation components (OS9, EDEM1, "
        "XTP3, DERLIN3) are broadly induced, while the extractase P97 falls and the "
        "proteasome readout 26SCP is model-dependent. HRD1 rises only with extracellular "
        "CypA. Net picture: cells attempt to upscale ERAD recognition, but extraction/"
        "degradation capacity is not uniformly reinforced — a recipe for unresolved ER load.",
        sty["BodyJust"],
    ))
    story.append(Paragraph(
        "<b>UPR:</b> All three sensors rise under OA and intracellular CypA, aligning with "
        "canonical ER-stress activation. Extracellular CypA does not copy this program "
        "(IRE1a even decreases), implying distinct signaling from secreted CypA versus "
        "intracellular proteostasis stress.",
        sty["BodyJust"],
    ))
    story.append(Paragraph(
        "<b>Amyloid/inflammation periphery:</b> CD147↑ (OA, v-CypA), MMP-2/9↑ (all models), "
        "PPIA↑, and PSEN1↓ (OA, extra-CypA) link γ-secretase regulation, CypA receptor "
        "biology, and ECM breakdown. CAV1↓ may further alter APP membrane microdomain "
        "processing. MCT1/4↑ point to metabolic (lactate) rewiring accompanying inflammation.",
        sty["BodyJust"],
    ))

    # Quantitative tally
    def tally(key):
        up = sum(1 for g in GENES if g[key]["dir"] == "up")
        down = sum(1 for g in GENES if g[key]["dir"] == "down")
        up_ns = sum(1 for g in GENES if g[key]["dir"] == "up_ns")
        down_ns = sum(1 for g in GENES if g[key]["dir"] == "down_ns")
        flat = sum(1 for g in GENES if g[key]["dir"] == "flat")
        return up, down, up_ns, down_ns, flat

    story.append(Paragraph("<b>5. Quantitative cross-model tally (n = 24 genes)</b>", sty["GeneHead"]))
    oa_t, vc_t, ex_t = tally("oa"), tally("vcypa"), tally("cypawt")
    story.append(Paragraph(
        f"<b>OA vs DMSO:</b> {oa_t[0]} significant ↑, {oa_t[1]} significant ↓, "
        f"{oa_t[2]} ↑ns, {oa_t[3]} ↓ns, {oa_t[4]} flat. "
        f"<b>v-CypA:</b> {vc_t[0]} significant ↑, {vc_t[1]} significant ↓, "
        f"{vc_t[2]} ↑ns, {vc_t[3]} ↓ns, {vc_t[4]} flat. "
        f"<b>CypA(WT):</b> {ex_t[0]} significant ↑, {ex_t[1]} significant ↓, "
        f"{ex_t[2]} ↑ns, {ex_t[3]} ↓ns, {ex_t[4]} flat. "
        "OA and v-CypA are predominantly inductive for this panel; extracellular CypA "
        "retains many inductions but uniquely contributes several significant repressions "
        "(IRE1a, 26SCP, P97, PSEN1, CAV1) and fails to activate the UPR-sensor cluster.",
        sty["BodyJust"],
    ))

    story.append(Paragraph("<b>6. Conclusions</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "1. The 24-gene panel is not a uniform block: it resolves into a <b>shared core</b> "
        "(GCNT4↑, GCNT3↓, ERAD lectins↑, MMPs↑, MCTs↑, PPIA↑), <b>OA-biased</b> genes "
        "(FUT8, SEL1, strongest UPR), and <b>CypA-compartment–specific</b> genes "
        "(HRD1 extra-selective↑; UPR/CD147/26SCP dissociated between v-CypA and CypA(WT)).",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "2. <b>Intracellular and extracellular CypA are not interchangeable AD models</b> at "
        "the transcriptional level. Treating them as one “CypA model” would erase opposite "
        "behaviors (e.g., IRE1a, 26SCP) that are mechanistically informative.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "3. Graph-level significance marks generally support a coherent biology in which "
        "AD-like stress activates glycosylation and ERAD recognition while MMPs and "
        "metabolic transporters rise; tau-like OA stress is particularly effective at "
        "turning on UPR sensors and FUT8.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "4. Activity controls matter: WT > R55A for several inflammatory/ERAD genes "
        "supports enzymatic CypA signaling, but R55A-only or R55A≥WT effects warn that "
        "some responses are PPIase-independent (protein presence, receptor occupancy, or "
        "indirect stress).",
        sty["BulletBody"],
    ))

    story.append(Paragraph("<b>7. Perspectives</b>", sty["GeneHead"]))
    story.append(Paragraph(
        "• Prioritize follow-up protein-level and functional assays for concordant hits "
        "(GCNT4, OS9/EDEM1/XTP3, MMP-9, MCT4) and for divergent hubs (HRD1, IRE1a, 26SCP).",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• Test whether extracellular CypA→HRD1 induction actually increases APP "
        "ubiquitination/degradation, and whether P97 reduction limits that benefit.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• Dissect CD147 dependence of MMP and MCT changes with blocking antibodies or "
        "knockdown, especially where WT > R55A.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• Clarify GCNT3↓ versus GCNT4/5↑ by glycomic profiling of O-glycans under each "
        "model — a direct bridge from transcript graphs to the sugar code of AD.",
        sty["BulletBody"],
    ))
    story.append(Paragraph(
        "• Because PPIA itself rises under OA, endogenous CypA amplification may couple "
        "tau-phosphorylation stress to the CypA–CD147–MMP arm — a testable feed-forward loop.",
        sty["BulletBody"],
    ))

    story.append(Spacer(1, 0.4 * cm))
    story.append(Paragraph(
        "Method note: Statistical Breakdown tables on the right of each source page were "
        "ignored as requested. Calls are based on bar heights and significance glyphs "
        "printed on the graphs. Approximate fold changes are visual estimates.",
        sty["Small"],
    ))

    doc.build(story, onFirstPage=page_number, onLaterPages=page_number)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    build()
