# INSF Project 4026116 — Three AD Cell-Model Graph Assessment

Page-by-page RT-qPCR graph assessment for **INSF Project No. 4026116**, covering all 24 target genes across three Alzheimer disease cell models.

## Deliverable

- [`AD_Three_Models_Graph_Assessment.pdf`](AD_Three_Models_Graph_Assessment.pdf) (also under [`output/`](output/AD_Three_Models_Graph_Assessment.pdf))

## Scope

- **Included:** bar graphs only (direction + significance marks on plots)
- **Ignored:** right-hand “Statistical Breakdown” tables (as requested)

## Models evaluated per gene

1. **Okadaic acid (OA)** vs DMSO  
2. **Intracellular CypA (v-CypA)** vs Control and empty vector (pcDNA)  
3. **Extracellular CypA(WT)** vs Control and inactive CypA(R55A)

## PDF contents

- Master comparison matrix (24 genes × 3 models)
- Gene-by-gene assessments with cross-model comparison
- Constructive discussion, quantitative tally, conclusions, and perspectives

## Genes

FUT8, PPIL2, GCNT5, GCNT3, GCNT4, HRD1, DERLIN3, MCT4, OS9, EDEM1, CAV1, MMP-2, MMP-9, P97, 26SCP, PERK, ATF6, IRE1a, CD147, PPIA, PSEN1, MCT1, XTP3, SEL1

## Regenerate

```bash
python3 scripts/generate_ad_graph_assessment_pdf.py
```
