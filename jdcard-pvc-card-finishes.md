# JDcard PVC Card Finish Selection Guide

Compare card surfaces, white ink, coatings, relief, foils, holographic films and functional panels. Each entry pairs a design goal with artwork instructions and a physical proof check.

**21 records** · English · v1.0.0 · 2026-12-23

[CSV](jdcard-pvc-card-finishes.csv) · [JSON Lines](jdcard-pvc-card-finishes.jsonl)

## Example record

```json
{
  "id": "FN-007",
  "family": "underprint",
  "finish": "Selective white ink",
  "substrate": "Transparent PVC",
  "design_goal": "Opaque lettering beside a transparent window",
  "artwork_or_order_input": "Mask only the areas that need white backing and indicate viewing direction.",
  "proof_check": "Look for a white fringe around the logo against dark and light backgrounds.",
  "constraint": "Unmasked areas may show the background through the print.",
  "source_url": "https://www.vipcardjd.com/transparent-pvc-white-ink",
  "source_checked": "2026-12-23"
}
```

## Working with the data

Check the substrate before combining finishes. A press trial is essential when qualifying a holographic blank for a particular ink. The proof checks are editorial suggestions, with no measured pass rates, tolerances or certification claims.

Both UTF-8 files contain the same records in the same order. Load one format only. On Hugging Face the single `train` split reads the JSON Lines file. The split name is a loading convention. There is no held-out evaluation set.

Run this example in the directory containing the downloaded JSON Lines file.

```python
import json

with open("jdcard-pvc-card-finishes.jsonl", encoding="utf-8") as source:
    for line in source:
        row = json.loads(line)
        if row["family"] == "underprint":
            print(row["finish"], row["design_goal"], row["proof_check"], row["constraint"])
```

## Field guide

| Field | Meaning |
| --- | --- |
| `id` | Stable record identifier with prefix FN. |
| `family` | Process group. Handling includes temporary protection used before printing. |
| `finish` | Name of the finish or handling option. |
| `substrate` | Relevant card construction or catalog variant. |
| `design_goal` | Intended result on the finished card or blank. |
| `artwork_or_order_input` | Information to supply for planning. |
| `proof_check` | Suggested inspection on a physical sample. |
| `constraint` | Limitation or decision to confirm with the supplier. |
| `source_url` | Primary JDcard page for the product or guidance. |
| `source_checked` | Date the page was checked (YYYY-MM-DD). |

## Sources and method

[JDcard](https://www.vipcardjd.com/) is the custom card brand of Hangzhou Gold Point Technology Co., Ltd. This collection summarizes public English product pages and buyer guides with AI assistance. The source link identifies the basis for each record. Scenarios, wording and suggested checks were written for this release. No customer files, identities or order logs were used.

The collection describes one supplier. Specifications and minimums may change. Confirm the current template, quote and sample for your particular order. For a correction, cite the record ID and relevant page when contacting JDcard through its website.

- [Custom PVC Business Cards · 200-Card Minimum](https://www.vipcardjd.com/products/business-cards)
- [Embossed PVC Cards — Raised Text & Gold Foil Manufacturer](https://www.vipcardjd.com/embossed-pvc-cards)
- [Custom-Size Holographic PVC Cards](https://www.vipcardjd.com/holographic-laser-cards)
- [Wholesale PVC Membership & Gift Cards from China](https://www.vipcardjd.com/products/membership-vip)
- [UV Printable Holographic Card Blanks — Blank PVC Stock](https://www.vipcardjd.com/uv-printable-holographic-card-blanks)
- [Transparent PVC Cards with White Ink Printing](https://www.vipcardjd.com/transparent-pvc-white-ink)

## Attribution and rights

Suggested citation — JDcard, *PVC Card Finish Selection Guide*, version 1.0.0, 2026-12-23. No separate open license is granted with this release.
