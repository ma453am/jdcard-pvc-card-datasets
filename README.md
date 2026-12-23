# JDcard PVC card datasets

Three English reference datasets from [JDcard](https://www.vipcardjd.com/), the custom card brand of Hangzhou Gold Point Technology Co., Ltd. Use them to compare print specifications, prepare a purchase request or plan a sample inspection.

**Version 1.0.0** · 93 records · 21 supplier pages · 2026-12-23

| Dataset and field guide | Records | Files |
| --- | ---: | --- |
| [PVC Card Printing Specifications](jdcard-pvc-card-specifications.md) | 36 | [CSV](jdcard-pvc-card-specifications.csv) · [JSONL](jdcard-pvc-card-specifications.jsonl) |
| [Custom Card Procurement Q&A](jdcard-card-procurement-qa.md) | 36 | [CSV](jdcard-card-procurement-qa.csv) · [JSONL](jdcard-card-procurement-qa.jsonl) |
| [PVC Card Finish Selection Guide](jdcard-pvc-card-finishes.md) | 21 | [CSV](jdcard-pvc-card-finishes.csv) · [JSONL](jdcard-pvc-card-finishes.jsonl) |

## A worked example

A designer wants a glossy logo on a matte black business card. Start with the business card trim and canvas in **SP-005** through **SP-010**. Check the J001 stock restriction and separate spot UV layer in **FN-005**. Use **QA-024** to decide what needs a physical sample. Confirm a new template if the product or construction changes.

## Data quality and scope

Each dataset comes in two equivalent UTF-8 formats. Choose one to avoid counting each record twice. Keep the row ID and supplier URL with any result. The data guides contain Python examples and field definitions.

The records are AI-assisted summaries and illustrative scenarios based on public product information. They represent one supplier. They contain no private customer records, measured defect statistics or binding quotes. Confirm production requirements with the current supplier documentation.

To verify the downloaded files, run `python verify.py` in this directory using Python 3.9 or later. SHA256SUMS covers all six data files.

No separate open license is granted with this release.
