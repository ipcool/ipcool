# INSF Project 4026116 — AD Gene Cellular Roles Atlas

Single-PDF reference cataloging all genes detected in the Real-Time PCR analysis report for **INSF Project No. 4026116**.

## Deliverable

- [`AD_Genes_Cellular_Roles_Physiology_Pathology.pdf`](AD_Genes_Cellular_Roles_Physiology_Pathology.pdf) (also under [`output/`](output/AD_Genes_Cellular_Roles_Physiology_Pathology.pdf))

The PDF:

1. Lists all **24** gene/protein readouts from the PCR figures
2. Groups them into **9 cellular-role categories**
3. Describes each gene’s role in **physiology (health)** and **Alzheimer disease pathology**
4. Includes a master summary table and an integrated pathway map

## Categories

| Cellular role | Genes |
|---|---|
| Golgi glycosylation | FUT8, GCNT3, GCNT4, GCNT5 |
| ERAD & glycoprotein QC | HRD1, SEL1, DERLIN3, OS9, EDEM1, XTP3, P97 |
| UPS | 26SCP, PPIL2 |
| UPR / ER stress sensors | PERK, ATF6, IRE1a |
| Amyloid / γ-secretase | PSEN1, CD147 |
| Cyclophilins / PPIases | PPIA |
| Monocarboxylate transport | MCT1, MCT4 |
| Matrix metalloproteinases | MMP-2, MMP-9 |
| Caveolae trafficking | CAV1 |

## Regenerate

```bash
python3 scripts/generate_ad_genes_pdf.py
```
