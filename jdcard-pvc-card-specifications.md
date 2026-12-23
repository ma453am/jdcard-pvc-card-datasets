# JDcard PVC Card Printing Specifications

Look up a measurement or order threshold for a particular JDcard product. Keep the unit, rule and application note together.

**36 records** · English · v1.0.0 · 2026-12-23

[CSV](jdcard-pvc-card-specifications.csv) · [JSON Lines](jdcard-pvc-card-specifications.jsonl)

## Example record

```json
{
  "id": "SP-005",
  "product": "business_card",
  "attribute": "trim_width",
  "value": 88,
  "unit": "mm",
  "rule": "reference",
  "application_note": "Finished width after cutting the standard PVC business card.",
  "source_url": "https://www.vipcardjd.com/guides/pvc-card-artwork",
  "source_checked": "2026-12-23"
}
```

## Working with the data

Filter by product first. For boxed business cards, two boxes and 200 cards describe the same threshold in different units. Never add those rows. The 2 mm bleed applies only to the listed centered business card template.

Both UTF-8 files contain the same records in the same order. Load one format only. On Hugging Face the single `train` split reads the JSON Lines file. The split name is a loading convention. There is no held-out evaluation set.

Run this example in the directory containing the downloaded JSON Lines file.

```python
import json

with open("jdcard-pvc-card-specifications.jsonl", encoding="utf-8") as source:
    for line in source:
        row = json.loads(line)
        if row["product"] == "business_card":
            print(row["attribute"], row["value"], row["unit"], row["application_note"])
```

## Field guide

| Field | Meaning |
| --- | --- |
| `id` | Stable record identifier with prefix SP. |
| `product` | Product or process scope. A badge key ending in 70x100, 80x120 or 90x130 names a width and height in millimeters. |
| `attribute` | Quantity being specified. Trim describes finished size and canvas includes bleed. |
| `value` | Numeric value in JSONL. Parse the CSV field as a decimal. |
| `unit` | mm, dpi, cards, boxes, lanyards, pieces or sides. |
| `rule` | reference = listed baseline, option = one available choice, recommendation = preferred setup, conditional = template-specific, minimum = inclusive lower bound, exclusive_upper_bound = strictly below the value. |
| `application_note` | Condition or purchasing check to retain with the value. |
| `source_url` | Primary JDcard page for the product or guidance. |
| `source_checked` | Date the page was checked (YYYY-MM-DD). |

## Sources and method

[JDcard](https://www.vipcardjd.com/) is the custom card brand of Hangzhou Gold Point Technology Co., Ltd. This collection summarizes public English product pages and buyer guides with AI assistance. The source link identifies the basis for each record. Scenarios, wording and suggested checks were written for this release. No customer files, identities or order logs were used.

The collection describes one supplier. Specifications and minimums may change. Confirm the current template, quote and sample for your particular order. For a correction, cite the record ID and relevant page when contacting JDcard through its website.

- [PVC Card Artwork and Template Guide](https://www.vipcardjd.com/guides/pvc-card-artwork)
- [Custom PVC Exhibition Badges with Names & Lanyards](https://www.vipcardjd.com/products/pvc-event-exhibitor-badges)
- [PVC Gift Card Printing with Barcodes and Sleeves](https://www.vipcardjd.com/products/barcode-gift-cards)
- [Blank PVC Cards for Printing](https://www.vipcardjd.com/products/blank-cards)
- [Custom PVC Business Cards · 200-Card Minimum](https://www.vipcardjd.com/products/business-cards)
- [PVC Card Manufacturing FAQ — MOQ, Sampling, RFID & Pricing](https://www.vipcardjd.com/guides/faq)
- [Embossed PVC Cards — Raised Text & Gold Foil Manufacturer](https://www.vipcardjd.com/embossed-pvc-cards)
- [Custom-Size Holographic PVC Cards](https://www.vipcardjd.com/holographic-laser-cards)
- [PVC Card Minimum Order Guide](https://www.vipcardjd.com/guides/moq-guide)
- [Small Quantity Custom PVC Cards — From 1 Piece](https://www.vipcardjd.com/small-order-pvc-cards)
- [UV Printable Holographic Card Blanks — Blank PVC Stock](https://www.vipcardjd.com/uv-printable-holographic-card-blanks)
- [Variable Data ID Cards — Photo, Name, Number, QR Printing](https://www.vipcardjd.com/variable-data-id-cards)
- [Transparent PVC Cards with White Ink Printing](https://www.vipcardjd.com/transparent-pvc-white-ink)

## Attribution and rights

Suggested citation — JDcard, *PVC Card Printing Specifications*, version 1.0.0, 2026-12-23. No separate open license is granted with this release.
