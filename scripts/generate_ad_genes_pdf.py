#!/usr/bin/env python3
"""Generate a categorized PDF of Alzheimer-related genes from INSF Project 4026116.
Version 2 — official gene names, measured INSF panel behavior, literature anchors."""

import sys
sys.path.insert(0, "/workspace/scripts")
from ad_panel_data import GENES as PANEL

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

OUTPUT = "/workspace/output/AD_Genes_Cellular_Roles_Physiology_Pathology.pdf"
SOURCE = "INSF Project No. 4026116 (Real-Time PCR Data Analysis)"


# ---------------------------------------------------------------------------
# Color palette (scientific, non-generic)
# ---------------------------------------------------------------------------
INK = colors.HexColor("#1C2B33")
MUTED = colors.HexColor("#4A5C66")
ACCENT = colors.HexColor("#0B6E4F")
ACCENT_SOFT = colors.HexColor("#E6F2EE")
LINE = colors.HexColor("#C9D4DA")
HEADER_BG = colors.HexColor("#0F3D4C")
ROW_ALT = colors.HexColor("#F5F8F9")
PHYSIO_BG = colors.HexColor("#EEF6F3")
PATH_BG = colors.HexColor("#F8F1EE")
CAT_COLORS = {
    "glycosylation": colors.HexColor("#0B6E4F"),
    "erad": colors.HexColor("#1B4F72"),
    "ups": colors.HexColor("#6B3FA0"),
    "upr": colors.HexColor("#A05A1B"),
    "amyloid": colors.HexColor("#8B1E3F"),
    "cyclophilin": colors.HexColor("#2E6B8A"),
    "mct": colors.HexColor("#3D6B4F"),
    "mmp": colors.HexColor("#7A4E2D"),
    "caveolae": colors.HexColor("#4A5568"),
}


def make_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="CoverTitle",
            fontName="Helvetica-Bold",
            fontSize=22,
            leading=28,
            textColor=HEADER_BG,
            alignment=TA_CENTER,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CoverSub",
            fontName="Helvetica",
            fontSize=11,
            leading=15,
            textColor=MUTED,
            alignment=TA_CENTER,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SectionHead",
            fontName="Helvetica-Bold",
            fontSize=13,
            leading=17,
            textColor=colors.white,
            alignment=TA_LEFT,
            spaceBefore=0,
            spaceAfter=0,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BodyJust",
            fontName="Helvetica",
            fontSize=9.5,
            leading=13,
            textColor=INK,
            alignment=TA_JUSTIFY,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="GeneName",
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=14,
            textColor=HEADER_BG,
            spaceBefore=2,
            spaceAfter=2,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Alias",
            fontName="Helvetica-Oblique",
            fontSize=8.5,
            leading=11,
            textColor=MUTED,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="LabelPhys",
            fontName="Helvetica-Bold",
            fontSize=8.5,
            leading=11,
            textColor=ACCENT,
            spaceBefore=2,
            spaceAfter=1,
        )
    )
    styles.add(
        ParagraphStyle(
            name="LabelPath",
            fontName="Helvetica-Bold",
            fontSize=8.5,
            leading=11,
            textColor=colors.HexColor("#8B3A2A"),
            spaceBefore=2,
            spaceAfter=1,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CellText",
            fontName="Helvetica",
            fontSize=8.5,
            leading=11.5,
            textColor=INK,
            alignment=TA_JUSTIFY,
        )
    )
    styles.add(
        ParagraphStyle(
            name="TOCItem",
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            textColor=INK,
            leftIndent=8,
            spaceAfter=3,
        )
    )
    styles.add(
        ParagraphStyle(
            name="FooterNote",
            fontName="Helvetica",
            fontSize=8,
            leading=10,
            textColor=MUTED,
            alignment=TA_CENTER,
        )
    )
    styles.add(
        ParagraphStyle(
            name="TableHead",
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=colors.white,
            alignment=TA_CENTER,
        )
    )
    styles.add(
        ParagraphStyle(
            name="TableCell",
            fontName="Helvetica",
            fontSize=7.5,
            leading=10,
            textColor=INK,
            alignment=TA_LEFT,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SmallCenter",
            fontName="Helvetica",
            fontSize=8.5,
            leading=11,
            textColor=MUTED,
            alignment=TA_CENTER,
        )
    )
    return styles


CATEGORIES = [
    {
        "key": "glycosylation",
        "title": "1. Golgi Glycosylation / Glycosyltransferases",
        "intro": (
            "These enzymes remodel N- and O-linked glycans in the Golgi. Proper "
            "glycosylation guides protein folding, trafficking, receptor signaling, "
            "and immune recognition. In AD, abnormal glycosylation of APP, tau, and "
            "surface receptors alters processing, aggregation propensity, and "
            "neuroinflammatory tone."
        ),
        "genes": [
            {
                "symbol": "FUT8",
                "aliases": "α1,6-Fucosyltransferase; core-fucosyltransferase",
                "physiology": (
                    "Catalyzes addition of α1,6-fucose to the innermost GlcNAc of "
                    "N-glycans (core fucosylation). Core fucose modulates antibody "
                    "effector functions, growth-factor receptor signaling, and "
                    "immune-cell activation thresholds."
                ),
                "pathology": (
                    "Upregulated in AD brain and Aβ-oligomer–activated microglia. "
                    "FUT8-driven core fucosylation supports Aβ-induced microglial "
                    "pro-inflammatory cytokine induction and phagocytic deficits; "
                    "FUT8/GCNT4 have also been flagged as AD-predictive "
                    "glycosylation genes. Inhibition of FUT8 dampens Aβ-driven "
                    "microglial activation."
                ),
            },
            {
                "symbol": "GCNT3",
                "aliases": "β1,6-N-acetylglucosaminyltransferase 3; C2GnT-M",
                "physiology": (
                    "Golgi glycosyltransferase that builds core 2, core 4, and I "
                    "branches on mucin-type O-glycans. O-glycan branching affects "
                    "mucin barrier properties, selectin binding, and glycoprotein "
                    "stability."
                ),
                "pathology": (
                    "Dysregulated O-glycan branching can alter APP/tau glycoforms "
                    "and extracellular matrix/adhesion cues. In the INSF PCR panel, "
                    "GCNT3 was responsive to okadaic-acid (tau-hyperphosphorylation "
                    "model) and CypA contexts, consistent with glycosylation "
                    "remodeling under AD-relevant stress."
                ),
            },
            {
                "symbol": "GCNT4",
                "aliases": "β1,6-N-acetylglucosaminyltransferase 4; C2GnT3",
                "physiology": (
                    "Mediates β1,6-GlcNAc branching of O-glycans (core 2–type "
                    "structures). Contributes to maturation of secreted and "
                    "membrane glycoproteins during Golgi transit."
                ),
                "pathology": (
                    "Identified as a predictive / co-regulated AD marker linked to "
                    "abnormal Golgi glycosylation. Dysregulation may aggravate AD "
                    "progression via malformed glycans that impair protein "
                    "quality control, trafficking, and clearance under metabolic "
                    "or oxidative stress."
                ),
            },
            {
                "symbol": "GCNT5",
                "aliases": "β1,6-N-acetylglucosaminyltransferase 5; IGnT",
                "physiology": (
                    "Adds β1,6-linked GlcNAc to galactose residues, generating "
                    "I-branched polylactosamine structures that shape "
                    "cell–cell recognition and glycoprotein half-life."
                ),
                "pathology": (
                    "Altered branching of complex glycans in AD can change "
                    "synaptic receptor display and inflammatory glycoprotein "
                    "profiles. Expression shifts in CypA/okadaic-acid models "
                    "suggest GCNT5 is part of the broader AD-linked "
                    "glycosylation signature."
                ),
            },
        ],
    },
    {
        "key": "erad",
        "title": "2. ER-Associated Degradation (ERAD) & Glycoprotein QC",
        "intro": (
            "ERAD identifies terminally misfolded ER proteins, retrotranslocates "
            "them to the cytosol, ubiquitinates them, and delivers them to the "
            "proteasome. The HRD1–SEL1L branch, assisted by lectins (OS9, XTP3-B), "
            "mannosidase-like EDEM1, Derlins, and p97/VCP, is central to clearing "
            "APP and other clients. Failure of ERAD elevates ER stress and Aβ."
        ),
        "genes": [
            {
                "symbol": "HRD1",
                "aliases": "SYVN1; Synoviolin; HMG-CoA reductase degradation 1",
                "physiology": (
                    "ER-membrane RING-finger E3 ubiquitin ligase of the "
                    "SEL1L–HRD1 ERAD complex. Ubiquitinates misfolded luminal and "
                    "membrane clients to mark them for proteasomal destruction; "
                    "induced by ER stress (ATF6 / IRE1–XBP1 axes)."
                ),
                "pathology": (
                    "Directly binds, ubiquitinates, and degrades APP, lowering Aβ "
                    "generation. HRD1 protein is reduced / insolubilized in AD "
                    "cortex; loss of HRD1 causes APP accumulation, increased Aβ, "
                    "ER stress, and neuronal apoptosis. Thus HRD1 is both an APP "
                    "clearance factor and a proposed AD therapeutic node."
                ),
            },
            {
                "symbol": "SEL1",
                "aliases": "SEL1L; Suppressor/enhancer of Lin-12-like 1",
                "physiology": (
                    "ER-luminal adaptor that stabilizes HRD1, recruits lectins "
                    "(OS9, XTP3-B), and loads glycoprotein substrates onto the "
                    "HRD1 ligase. Essential for HRD1 complex integrity and "
                    "substrate selection."
                ),
                "pathology": (
                    "Impaired SEL1L–HRD1 cooperation compromises APP and other "
                    "client disposal, amplifying proteotoxic load and UPR "
                    "signaling. SEL1L dysfunction therefore feeds the same "
                    "ERAD failure loop linked to Aβ overproduction."
                ),
            },
            {
                "symbol": "DERLIN3",
                "aliases": "DERL3; Derlin-3",
                "physiology": (
                    "ER-membrane protein of the Derlin family that participates "
                    "in retrotranslocation of ERAD substrates toward the cytosol "
                    "and couples client extraction to the HRD1 / p97 machinery."
                ),
                "pathology": (
                    "Altered Derlin expression under chronic ER stress (as in AD) "
                    "can bottleneck client extraction, allowing unfolded proteins "
                    "including APP-related species to linger in the ER and fuel "
                    "UPR-driven neurodegeneration."
                ),
            },
            {
                "symbol": "OS9",
                "aliases": "Osteosarcoma amplified 9; ER lectin OS-9",
                "physiology": (
                    "MRH-domain lectin that recognizes mannose-trimmed N-glycans "
                    "on misfolded glycoproteins and delivers them to SEL1L–HRD1 "
                    "for ubiquitination."
                ),
                "pathology": (
                    "OS9 is part of the glycoprotein triage system that can route "
                    "misfolded APP/ER clients to ERAD. Dysregulation skews the "
                    "balance between folding attempts and disposal, promoting "
                    "toxic protein buildup characteristic of AD ER stress."
                ),
            },
            {
                "symbol": "EDEM1",
                "aliases": "ER degradation-enhancing α-mannosidase-like protein 1",
                "physiology": (
                    "Mannosidase-related ER protein that accelerates mannose "
                    "trimming of terminally misfolded N-glycoproteins, marking "
                    "them for OS9/XTP3-B recognition and ERAD."
                ),
                "pathology": (
                    "EDEM1 induction is a classic UPR output. In AD-like ER "
                    "stress, persistent EDEM1 engagement signals overload of the "
                    "folding machinery; inadequate ERAD capacity despite EDEM1 "
                    "activation favors amyloidogenic and proteotoxic outcomes."
                ),
            },
            {
                "symbol": "XTP3",
                "aliases": "XTP3-B; ERLEC1; ER lectin 1",
                "physiology": (
                    "Dual MRH-domain ER lectin that, with OS9, recognizes "
                    "trimmed N-glycans and hands substrates to SEL1L–HRD1. "
                    "Structural work shows XTP3-B as a core component of the "
                    "human HRD1 complex."
                ),
                "pathology": (
                    "Loss or imbalance of XTP3-B/OS9 lectin function weakens "
                    "glycoprotein ERAD, contributing to unresolved ER stress "
                    "and impaired clearance of AD-relevant clients."
                ),
            },
            {
                "symbol": "P97",
                "aliases": "VCP; Valosin-containing protein; CDC48",
                "physiology": (
                    "AAA+ ATPase that extracts ubiquitinated ERAD substrates "
                    "from the membrane/channel and delivers them to the "
                    "proteasome. Also acts in autophagy, endosomal trafficking, "
                    "and DNA damage responses."
                ),
                "pathology": (
                    "VCP/p97 dysfunction impairs extraction of ubiquitinated "
                    "clients (including APP routed via HRD1), causing "
                    "intracellular protein aggregation and ER stress. VCP "
                    "mutations cause multisystem proteinopathy with "
                    "neurodegenerative overlap, underscoring its quality-control "
                    "role relevant to AD proteostasis failure."
                ),
            },
        ],
    },
    {
        "key": "ups",
        "title": "3. Ubiquitin–Proteasome System (UPS)",
        "intro": (
            "The UPS is the principal cytosolic route that degrades ERAD "
            "substrates after retrotranslocation. Proteasome insufficiency is a "
            "recurring feature of aging and AD brains and allows Aβ, tau, and "
            "other clients to accumulate."
        ),
        "genes": [
            {
                "symbol": "26SCP",
                "aliases": "26S proteasome (core particle / proteasome complex readout)",
                "physiology": (
                    "The 26S proteasome (20S core + 19S regulatory particles) "
                    "cleaves polyubiquitinated proteins into peptides. It is the "
                    "terminal effector of ERAD and general cellular proteostasis."
                ),
                "pathology": (
                    "Proteasome activity declines with aging and in AD, "
                    "exacerbating accumulation of ubiquitinated APP fragments, "
                    "tau, and UPR clients. Altered 26SCP expression in CypA "
                    "contexts in the INSF panel fits an UPS-remodeling signature "
                    "under AD-related stress."
                ),
            },
            {
                "symbol": "PPIL2",
                "aliases": "Peptidylprolyl isomerase-like 2; Cyclophilin 60 (Cyp60)",
                "physiology": (
                    "Nuclear/cytoplasmic cyclophilin-family PPIase involved in "
                    "protein folding, snRNP biogenesis, and interactions with "
                    "ubiquitin-related pathways. Helps maintain conformational "
                    "plasticity of client proteins."
                ),
                "pathology": (
                    "Reported among altered UPS-linked components in AD-related "
                    "settings. Disturbed PPIL2 activity may impair folding/"
                    "ubiquitin coupling and compound proteostasis failure "
                    "alongside HRD1–proteasome dysfunction."
                ),
            },
        ],
    },
    {
        "key": "upr",
        "title": "4. Unfolded Protein Response (UPR) / ER Stress Sensors",
        "intro": (
            "Three ER transmembrane sensors—PERK, ATF6, and IRE1α—detect "
            "unfolded-protein load and launch adaptive (or, if chronic, "
            "apoptotic) transcriptional and translational programs. Sustained "
            "UPR is well documented in AD neurons and links ERAD failure to "
            "synaptic loss and cell death."
        ),
        "genes": [
            {
                "symbol": "PERK",
                "aliases": "EIF2AK3; PKR-like ER kinase",
                "physiology": (
                    "Phosphorylates eIF2α to attenuate global translation while "
                    "allowing ATF4-dependent stress-gene expression. Limits "
                    "new protein influx into an overloaded ER."
                ),
                "pathology": (
                    "Chronic PERK–eIF2α signaling in AD represses synaptic "
                    "protein synthesis, worsens memory-related plasticity, and "
                    "can tip cells toward apoptosis. Okadaic-acid and related "
                    "models often show PERK induction with tau/"
                    "proteotoxic stress."
                ),
            },
            {
                "symbol": "ATF6",
                "aliases": "Activating transcription factor 6",
                "physiology": (
                    "Upon ER stress, ATF6 traffics to the Golgi, is cleaved, and "
                    "the cytosolic fragment induces ER chaperones and ERAD "
                    "genes (including components that support HRD1/SEL1L)."
                ),
                "pathology": (
                    "ATF6 helps clear APP via ERAD induction, but persistent "
                    "activation reflects unresolved ER stress in AD. Imbalance "
                    "between ATF6-driven adaptation and ongoing Aβ/tau load "
                    "sustains a maladaptive UPR."
                ),
            },
            {
                "symbol": "IRE1a",
                "aliases": "IRE1α; ERN1; Inositol-requiring enzyme 1α",
                "physiology": (
                    "Endoribonuclease/kinase that splices XBP1 mRNA to produce "
                    "XBP1s, a transcription factor inducing chaperones, lipid "
                    "biosynthesis, and ERAD components. Also performs RIDD "
                    "(regulated IRE1-dependent decay)."
                ),
                "pathology": (
                    "IRE1–XBP1 can promote APP disposal through ERAD "
                    "upregulation; however, prolonged IRE1 signaling activates "
                    "JNK and inflammatory pathways that drive neurodegeneration "
                    "and synaptic injury in AD."
                ),
            },
        ],
    },
    {
        "key": "amyloid",
        "title": "5. Amyloid Processing / γ-Secretase Axis",
        "intro": (
            "Sequential cleavage of APP by β- and γ-secretases generates Aβ "
            "peptides. Presenilin-1 is the catalytic core of γ-secretase; "
            "CD147/basigin modulates γ-secretase activity and links amyloid "
            "metabolism to MMP induction and neuroinflammation."
        ),
        "genes": [
            {
                "symbol": "PSEN1",
                "aliases": "Presenilin-1; γ-secretase catalytic subunit",
                "physiology": (
                    "Aspartyl protease subunit of the γ-secretase complex that "
                    "cleaves type-I transmembrane proteins (APP, Notch, and "
                    "others), enabling physiologic signaling and membrane "
                    "protein turnover."
                ),
                "pathology": (
                    "PSEN1 mutations are the most common cause of autosomal-"
                    "dominant early-onset AD and shift Aβ production toward the "
                    "more amyloidogenic Aβ42 species. Even without mutation, "
                    "altered PSEN1 dosage/activity changes Aβ42/40 ratios and "
                    "synaptic homeostasis."
                ),
            },
            {
                "symbol": "CD147",
                "aliases": "BSG; Basigin; EMMPRIN",
                "physiology": (
                    "Transmembrane immunoglobulin-family protein; a regulatory "
                    "subunit associated with the γ-secretase complex. Also "
                    "induces matrix metalloproteinases and supports lactate "
                    "transporter (MCT) trafficking at the cell surface."
                ),
                "pathology": (
                    "CD147 can restrain Aβ production as part of γ-secretase "
                    "regulation; its dysregulation links amyloid metabolism to "
                    "MMP-2/MMP-9–mediated extracellular remodeling and "
                    "neuroinflammation—converging pathways in AD pathogenesis."
                ),
            },
        ],
    },
    {
        "key": "cyclophilin",
        "title": "6. Cyclophilins / Peptidyl-Prolyl Isomerases",
        "intro": (
            "Cyclophilins catalyze cis–trans isomerization of proline peptide "
            "bonds, accelerating folding and conformational signaling. CypA "
            "(PPIA) is abundant in brain and immune cells and is a central "
            "experimental variable in the INSF CypA(WT)/CypA(R55A) PCR design."
        ),
        "genes": [
            {
                "symbol": "PPIA",
                "aliases": "Cyclophilin A; CypA",
                "physiology": (
                    "Cytosolic PPIase that assists protein folding, regulates "
                    "signaling complexes, and can be secreted as an "
                    "inflammatory mediator binding CD147. Supports leukocyte "
                    "activation and blood–brain barrier signaling contexts."
                ),
                "pathology": (
                    "Extracellular CypA–CD147 signaling promotes "
                    "neuroinflammation, MMP induction, and vascular injury—"
                    "processes that amplify AD pathology. Intracellular CypA "
                    "also interfaces with proteostasis; the INSF panel shows "
                    "many AD-linked genes responding to CypA WT vs R55A, "
                    "highlighting CypA as an upstream modulator of the "
                    "glycosylation–ERAD–UPR network."
                ),
            },
        ],
    },
    {
        "key": "mct",
        "title": "7. Monocarboxylate Transporters / Metabolic Support",
        "intro": (
            "Neurons and glia exchange lactate and other monocarboxylates via "
            "MCTs to sustain synaptic ATP. Metabolic decoupling is an early "
            "and persistent feature of AD. CD147 chaperones MCT trafficking, "
            "linking this category to the amyloid/inflammation axis."
        ),
        "genes": [
            {
                "symbol": "MCT1",
                "aliases": "SLC16A1; Monocarboxylate transporter 1",
                "physiology": (
                    "Bidirectional lactate/pyruvate/ketone transporter enriched "
                    "in endothelia, oligodendrocytes, and some neurons; "
                    "supports the astrocyte–neuron lactate shuttle and ketone "
                    "utilization."
                ),
                "pathology": (
                    "Altered MCT1 expression impairs energy substrate delivery "
                    "across the BBB and glia–neuron interface, worsening "
                    "hypometabolism that characterizes AD cortex and "
                    "potentiating neuronal vulnerability to Aβ/tau stress."
                ),
            },
            {
                "symbol": "MCT4",
                "aliases": "SLC16A3; Monocarboxylate transporter 4",
                "physiology": (
                    "High-capacity lactate exporter typical of glycolytic "
                    "astrocytes and activated myeloid cells; clears lactate "
                    "produced by aerobic glycolysis."
                ),
                "pathology": (
                    "MCT4 induction accompanies reactive glial metabolism and "
                    "inflammatory reprogramming. Mis-tuned MCT4 can disturb "
                    "lactate supply to neurons and couple metabolic stress to "
                    "neuroinflammation in AD."
                ),
            },
        ],
    },
    {
        "key": "mmp",
        "title": "8. Matrix Metalloproteinases / Extracellular Remodeling",
        "intro": (
            "MMP-2 and MMP-9 remodel basement membranes and perineuronal "
            "nets, process APP/Aβ and other substrates, and open routes for "
            "leukocyte entry. They are induced downstream of CD147 and "
            "inflammatory cyclophilin signaling."
        ),
        "genes": [
            {
                "symbol": "MMP-2",
                "aliases": "Matrix metalloproteinase-2; Gelatinase A",
                "physiology": (
                    "Zn-dependent endopeptidase that cleaves collagen IV, "
                    "gelatin, and other ECM components during physiologic "
                    "tissue remodeling and angiogenesis."
                ),
                "pathology": (
                    "In AD, MMP-2 can degrade Aβ but also destabilize the BBB "
                    "and synapses when over-activated. Net effect depends on "
                    "timing and compartment; chronic elevation often tracks "
                    "vascular and inflammatory injury."
                ),
            },
            {
                "symbol": "MMP-9",
                "aliases": "Matrix metalloproteinase-9; Gelatinase B",
                "physiology": (
                    "Inducible gelatinase released by neurons, glia, and "
                    "leukocytes; processes ECM, cytokines, and growth-factor "
                    "precursors during plasticity and repair."
                ),
                "pathology": (
                    "MMP-9 is frequently upregulated in AD and contributes to "
                    "BBB leakage, neuroinflammation, and synaptic ECM "
                    "breakdown. Together with MMP-2 and CD147, it forms an "
                    "inflammation–remodeling module responsive to CypA."
                ),
            },
        ],
    },
    {
        "key": "caveolae",
        "title": "9. Membrane Microdomains / Caveolae Trafficking",
        "intro": (
            "Caveolae are cholesterol-rich membrane pits that organize "
            "signaling receptors, endocytosis, and lipid homeostasis. APP "
            "processing and receptor trafficking are sensitive to caveolar "
            "integrity."
        ),
        "genes": [
            {
                "symbol": "CAV1",
                "aliases": "Caveolin-1",
                "physiology": (
                    "Coat protein essential for caveolae formation; scaffolds "
                    "signaling molecules, regulates cholesterol trafficking, "
                    "and modulates endocytosis of membrane proteins."
                ),
                "pathology": (
                    "Caveolin-1 alterations change APP localization within "
                    "lipid rafts/caveolae and can shift amyloidogenic vs "
                    "non-amyloidogenic processing. CAV1 also influences "
                    "neurovascular coupling and inflammatory receptor "
                    "clustering relevant to AD progression."
                ),
            },
        ],
    },
]


SUMMARY_ROWS = [
    ("FUT8", "Glycosylation", "Core fucosylation of N-glycans", "Aβ-microglia activation; AD-predictive glyco-marker"),
    ("GCNT3", "Glycosylation", "O-glycan core 2/4 & I branching", "Stress-responsive O-glycan remodeling in AD models"),
    ("GCNT4", "Glycosylation", "O-glycan β1,6 branching", "AD-predictive / co-regulated glycosylation marker"),
    ("GCNT5", "Glycosylation", "I-branched polylactosamine", "Altered glycan branching under AD-related stress"),
    ("HRD1", "ERAD", "E3 ligase; ubiquitinates APP", "Reduced in AD cortex → APP/Aβ accumulation"),
    ("SEL1", "ERAD", "HRD1 adaptor / stabilizer", "ERAD failure amplifies ER stress & Aβ"),
    ("DERLIN3", "ERAD", "Retrotranslocation channel aid", "Bottleneck under chronic ER stress"),
    ("OS9", "ERAD", "Lectin; mannose-trimmed N-glycans", "Mis-triage of misfolded glycoprotein clients"),
    ("EDEM1", "ERAD", "Mannose trimming for ERAD", "UPR-induced; signals unresolved ER load"),
    ("XTP3", "ERAD", "Lectin ERLEC1/XTP3-B", "Impaired lectin-ERAD → proteotoxicity"),
    ("P97", "ERAD/UPS", "VCP AAA+ extractase", "Failed client extraction → aggregation"),
    ("26SCP", "UPS", "26S proteasome effector", "Proteasome decline → Aβ/tau buildup"),
    ("PPIL2", "UPS / PPIase", "Cyclophilin 60 folding/UPS link", "Altered UPS component in AD contexts"),
    ("PERK", "UPR", "eIF2α kinase; translation control", "Chronic PERK impairs synapses / promotes death"),
    ("ATF6", "UPR", "Induces chaperones & ERAD genes", "Persistent UPR; APP clearance vs maladaptation"),
    ("IRE1a", "UPR", "XBP1 splicing / RIDD", "Adaptive ERAD vs chronic JNK inflammation"),
    ("PSEN1", "Amyloid", "γ-secretase catalytic core", "EOAD mutations; Aβ42/40 shift"),
    ("CD147", "Amyloid / Inflammation", "γ-secretase regulator; MMP inducer", "Links Aβ, MMPs, MCT trafficking, CypA"),
    ("PPIA", "Cyclophilin", "CypA folding & secreted DAMP", "CypA–CD147 neuroinflammation axis"),
    ("MCT1", "Metabolism", "Lactate/ketone transport", "BBB/glia energy failure in AD"),
    ("MCT4", "Metabolism", "Glycolytic lactate export", "Reactive glia metabolic rewiring"),
    ("MMP-2", "ECM", "Gelatinase A remodeling", "Aβ cleavage vs BBB/synaptic injury"),
    ("MMP-9", "ECM", "Gelatinase B remodeling", "BBB leak, inflammation, ECM breakdown"),
    ("CAV1", "Caveolae", "Caveolae coat / raft scaffold", "Alters APP raft processing & signaling"),
]


def section_banner(title, color, styles, width):
    data = [[Paragraph(title, styles["SectionHead"])]]
    t = Table(data, colWidths=[width])
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), color),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("ROUNDEDCORNERS", [4, 4, 4, 4]),
            ]
        )
    )
    return t


PANEL_BY_SYMBOL = {g["symbol"]: g for g in PANEL}


def panel_line(symbol):
    p = PANEL_BY_SYMBOL.get(symbol)
    if not p:
        return ""
    def fmt(vals, call):
        v = vals[-1]
        mark = {"up": "*", "down": "*"}.get(call, "ns")
        arrow = "↑" if call.startswith("up") else ("↓" if call.startswith("down") else "→")
        return f"{v:.2f}{arrow}({mark})"
    return (
        f"<b>INSF 4026116 panel (measured):</b> OA {p['oa'][1]:.2f} ({p['sig_oa']['OA vs DMSO']}); "
        f"v-CypA {p['vc'][2]:.2f} ({p['sig_vc']['Control vs v-CypA']} vs Control); "
        f"CypA(WT) {p['wt'][2]:.2f} ({p['sig_wt']['Control vs WT']} vs Control)."
    )


def gene_block(gene, styles, width):
    phys_label = Paragraph("Physiology (health)", styles["LabelPhys"])
    phys = Paragraph(gene["physiology"], styles["CellText"])
    path_label = Paragraph("Pathology (Alzheimer disease)", styles["LabelPath"])
    path = Paragraph(gene["pathology"], styles["CellText"])
    panel = Paragraph(panel_line(gene["symbol"]), styles["CellText"])

    inner = Table(
        [
            [Paragraph(gene["symbol"], styles["GeneName"])],
            [Paragraph(gene["aliases"], styles["Alias"])],
            [phys_label],
            [phys],
            [path_label],
            [path],
            [panel],
        ],
        colWidths=[width - 12],
    )
    inner.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 2), (-1, 3), PHYSIO_BG),
                ("BACKGROUND", (0, 4), (-1, 5), PATH_BG),
                ("BACKGROUND", (0, 6), (-1, 6), colors.HexColor("#EEF2F5")),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                ("BOX", (0, 0), (-1, -1), 0.6, LINE),
                ("LINEBELOW", (0, 1), (-1, 1), 0.4, LINE),
            ]
        )
    )
    return KeepTogether([inner, Spacer(1, 8)])


def add_page_number(canvas, doc):
    canvas.saveState()
    page = canvas.getPageNumber()
    text = f"AD Gene Atlas  ·  INSF 4026116  ·  Page {page}"
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawCentredString(A4[0] / 2, 12 * mm, text)
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(18 * mm, 16 * mm, A4[0] - 18 * mm, 16 * mm)
    canvas.restoreState()


def build():
    styles = make_styles()
    doc = SimpleDocTemplate(
        OUTPUT,
        pagesize=A4,
        leftMargin=1.6 * cm,
        rightMargin=1.6 * cm,
        topMargin=1.5 * cm,
        bottomMargin=2.0 * cm,
        title="Cellular Roles of Alzheimer-Associated Genes — INSF 4026116",
        author="Generated from INSF Project No. 4026116 gene panel",
    )
    width = A4[0] - doc.leftMargin - doc.rightMargin
    story = []

    # Cover
    story.append(Spacer(1, 1.2 * cm))
    story.append(Paragraph("Cellular Roles of Genes Linked to<br/>Alzheimer Disease Pathology", styles["CoverTitle"]))
    story.append(Spacer(1, 0.3 * cm))
    story.append(
        Paragraph(
            "Categorization by cellular function with physiology (health)<br/>"
            "and pathology (AD) descriptions",
            styles["CoverSub"],
        )
    )
    story.append(Spacer(1, 0.4 * cm))
    story.append(
        Paragraph(
            f"Source panel: <b>{SOURCE}</b><br/>"
            "Genes detected from Real-Time PCR expression figures "
            "(DMSO vs okadaic acid; Control / pcDNA / v-CypA; "
            "CypA R55A vs WT).",
            styles["SmallCenter"],
        )
    )
    story.append(Spacer(1, 0.6 * cm))

    overview = (
        "Twenty-four gene/protein readouts were identified in the uploaded "
        "INSF PCR report. They converge on a coherent AD network: "
        "<b>Golgi glycosylation</b> (FUT8, GCNT3/4/5), "
        "<b>ERAD glycoprotein quality control</b> (HRD1, SEL1, DERLIN3, OS9, "
        "EDEM1, XTP3, P97), <b>UPS</b> (26SCP, PPIL2), "
        "<b>UPR sensors</b> (PERK, ATF6, IRE1α), "
        "<b>amyloid/γ-secretase</b> (PSEN1, CD147), "
        "<b>cyclophilin signaling</b> (PPIA), "
        "<b>metabolic transport</b> (MCT1, MCT4), "
        "<b>ECM remodeling</b> (MMP-2, MMP-9), and "
        "<b>caveolar trafficking</b> (CAV1). "
        "Together they illustrate how CypA-linked stress, glycosylation "
        "errors, failed APP disposal, chronic ER stress, and inflammatory "
        "ECM remodeling reinforce Alzheimer pathology."
    )
    story.append(Paragraph(overview, styles["BodyJust"]))
    story.append(Spacer(1, 0.4 * cm))

    # Master table
    story.append(section_banner("Master summary — all detected genes", HEADER_BG, styles, width))
    story.append(Spacer(1, 0.25 * cm))

    header = [
        Paragraph("Gene", styles["TableHead"]),
        Paragraph("Category", styles["TableHead"]),
        Paragraph("Physiology (short)", styles["TableHead"]),
        Paragraph("AD pathology (short)", styles["TableHead"]),
    ]
    table_data = [header]
    for row in SUMMARY_ROWS:
        table_data.append([Paragraph(c, styles["TableCell"]) for c in row])

    col_w = [2.0 * cm, 2.6 * cm, 5.5 * cm, 6.2 * cm]
    # Adjust to page width
    scale = width / sum(col_w)
    col_w = [w * scale for w in col_w]

    summary = Table(table_data, colWidths=col_w, repeatRows=1)
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), HEADER_BG),
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    for i in range(1, len(table_data)):
        if i % 2 == 0:
            style_cmds.append(("BACKGROUND", (0, i), (-1, i), ROW_ALT))
    summary.setStyle(TableStyle(style_cmds))
    story.append(summary)
    story.append(PageBreak())

    # Category details
    for cat in CATEGORIES:
        color = CAT_COLORS[cat["key"]]
        blocks = [section_banner(cat["title"], color, styles, width), Spacer(1, 0.2 * cm)]
        blocks.append(Paragraph(cat["intro"], styles["BodyJust"]))
        blocks.append(Spacer(1, 0.15 * cm))
        story.append(KeepTogether(blocks[:2] + [blocks[2]]))
        for g in cat["genes"]:
            story.append(gene_block(g, styles, width))
        story.append(Spacer(1, 0.15 * cm))

    # Pathway integration
    story.append(PageBreak())
    story.append(section_banner("Integrated AD pathway map (conceptual)", HEADER_BG, styles, width))
    story.append(Spacer(1, 0.3 * cm))
    integration = (
        "<b>1. Stress entry points.</b> Okadaic-acid–like phosphatase inhibition "
        "(tau hyperphosphorylation model) and CypA (PPIA) activity remodel "
        "transcription of glycosylation, ERAD, UPR, MMP, and MCT genes.<br/><br/>"
        "<b>2. Glycosylation branch.</b> FUT8 and GCNT3/4/5 alter N-/O-glycan "
        "structures on APP, receptors, and immune glycoproteins → defective "
        "folding cues and inflammatory activation (especially FUT8 in microglia).<br/><br/>"
        "<b>3. ERAD/UPS branch.</b> EDEM1 trims mannoses → OS9/XTP3 recognize "
        "clients → SEL1 loads HRD1 → DERLIN3/p97 extract → 26S proteasome "
        "degrades. HRD1 directly clears APP; failure raises Aβ and ER stress. "
        "PPIL2 participates as an altered UPS-associated PPIase.<br/><br/>"
        "<b>4. UPR sensors.</b> PERK, ATF6, and IRE1α sense the overload, induce "
        "chaperones/ERAD, but chronic signaling suppresses translation and "
        "activates apoptotic/inflammatory outputs.<br/><br/>"
        "<b>5. Amyloid &amp; inflammation periphery.</b> PSEN1 generates Aβ; "
        "CD147 tunes γ-secretase and induces MMP-2/MMP-9; secreted CypA engages "
        "CD147; CAV1 positions APP in membrane microdomains; MCT1/MCT4 couple "
        "metabolic failure to glial reactivity."
    )
    story.append(Paragraph(integration, styles["BodyJust"]))
    story.append(Spacer(1, 0.4 * cm))

    story.append(section_banner("Key literature anchors", HEADER_BG, styles, width))
    story.append(Spacer(1, 0.25 * cm))
    refs = [
        "Kaneko M. et al. (2010) <i>J. Neurosci.</i> 30:3924 — “Loss of HRD1-mediated protein degradation causes amyloid precursor protein accumulation and amyloid-β generation”: HRD1 (SYVN1) ubiquitinates and degrades APP; HRD1 protein is reduced in AD cortex.",
        "Kaneko M., Nomura Y. (2012) <i>J. Pharmacol. Sci.</i> — review: HRD1 as an ER-stress-related molecule in AD; insolubilization of HRD1 protein in AD brain.",
        "(2024) <i>Glia</i> (doi:10.1002/glia.24345) — “The role of FUT8-catalyzed core fucosylation in Alzheimer's amyloid-β oligomer-induced activation of human microglia”: FUT8 upregulated in AD brain and 5xFAD microglia; FUT8 inhibition dampens Aβ-driven microglial activation.",
        "(2021) <i>Sci. Rep.</i> (doi:10.1038/s41598-021-93085-z) — machine-learning brain-transcriptome analysis identifying FUT8 and GCNT4 among AD-predictive Golgi glycosylation genes.",
        "(2025) <i>Signal Transduct. Target. Ther.</i> — “The role of ER-associated degradation and ER-phagy in health and disease”: SEL1L–HRD1 complex biology; OS9/XTP3-B lectins; Derlin and p97/VCP retrotranslocation machinery.",
        "(2025) <i>Nat. Commun.</i> (doi:10.1038/s41467-025-61143-z) — “Structural insights into the human HRD1 ubiquitin ligase complex”: cryo-EM of the HRD1–SEL1L–XTP3B ERAD complex with Derlin engagement.",
        "Selkoe D.J., Hardy J. (2016) <i>EMBO Mol. Med.</i> — amyloid-hypothesis framework; PSEN1 as the γ-secretase catalytic subunit and the major early-onset familial AD gene.",
        "Scheper W., Hoozemans J.J. (2015) <i>Acta Neuropathol.</i> — unfolded protein response (PERK, ATF6, IRE1α) activation in AD brain.",
        "Established vascular/neuroinflammatory literature — extracellular cyclophilin A (PPIA) signals through CD147 (EMMPRIN/BSG) to induce MMP-2/MMP-9; PPIL2 (cyclophilin 60) reported among altered UPS components in AD-related settings.",
        "AD metabolomics/transport literature — MCT1/MCT4 (SLC16A1/A3) astrocyte–neuron lactate-shuttle disruption and brain hypometabolism in Alzheimer disease.",
    ]
    for r in refs:
        story.append(Paragraph(f"• {r}", styles["BodyJust"]))

    story.append(Spacer(1, 0.3 * cm))
    notes = (
        "<b>Notes &amp; nomenclature.</b> Gene symbols follow common AD/"
        "cell-biology usage in the source PCR report: HRD1 = SYVN1; SEL1 = SEL1L; "
        "XTP3 = XTP3-B/ERLEC1; P97 = VCP; IRE1a = IRE1α/ERN1; CD147 = BSG; "
        "MCT1/4 = SLC16A1/A3; 26SCP denotes a 26S proteasome complex readout; "
        "CAV1 appears as “CA V1” in OCR of the source figures. Descriptions "
        "synthesize established physiology and peer-reviewed AD associations "
        "(HRD1–APP ERAD; FUT8 microglial core fucosylation; PSEN1 γ-secretase; "
        "UPR in AD; CypA–CD147–MMP axis) with the experimental context of "
        "INSF Project No. 4026116. The “INSF panel (measured)” line inside each "
        "gene card reports pixel-measured fold changes from the companion "
        "document <i>AD_Three_Models_Graph_Assessment.pdf</i>."
    )
    story.append(Paragraph(notes, styles["BodyJust"]))
    story.append(Spacer(1, 0.5 * cm))
    story.append(
        Paragraph(
            "Generated as a single reference PDF categorizing all genes detected "
            "in the uploaded Real-Time PCR analysis file.",
            styles["FooterNote"],
        )
    )

    doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    build()
