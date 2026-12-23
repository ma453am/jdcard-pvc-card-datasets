"""Check the six JDcard data files. Uses only the Python standard library."""
import csv
import hashlib
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent
expected = {
    "jdcard-pvc-card-specifications": ("SP", 36, ("product", "attribute", "value", "unit")),
    "jdcard-card-procurement-qa": ("QA", 36, ("question",)),
    "jdcard-pvc-card-finishes": ("FN", 21, ("finish",)),
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


sums = (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
checksums = {line.split()[1]: line.split()[0] for line in sums}
sources = set()
for stem, (prefix, count, keys) in expected.items():
    for ext in (".csv", ".jsonl"):
        path = root / (stem + ext)
        check(hashlib.sha256(path.read_bytes()).hexdigest() == checksums[path.name], path.name)
    rows = [json.loads(line) for line in (root / (stem + ".jsonl")).read_text(encoding="utf-8").splitlines()]
    with (root / (stem + ".csv")).open(encoding="utf-8", newline="") as stream:
        table = list(csv.DictReader(stream))
    check(len(rows) == len(table) == count, stem)
    check(len({tuple(row[k] for k in keys) for row in rows}) == count, "Duplicate in " + stem)
    for i, (row, csv_row) in enumerate(zip(rows, table), 1):
        rid = f"{prefix}-{i:03d}"
        check(row["id"] == rid and set(row) == set(rows[0]), rid)
        check({key: str(value) for key, value in row.items()} == csv_row, "CSV discrepancy at " + rid)
        check(all(x.strip() and x[0] not in "=+-@" for x in csv_row.values()), rid)
        check(re.fullmatch(r"https://www\.vipcardjd\.com/[a-z0-9/-]+", row["source_url"]), rid)
        check(re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["source_checked"]), rid)
        sources.add(row["source_url"])
        if prefix == "SP":
            check(isinstance(row["value"], (int, float)) and row["value"] > 0, rid)
    if prefix == "SP":
        card = {r["attribute"]: r["value"] for r in rows if r["product"] == "business_card"}
        for axis in ("width", "height"):
            check(card["canvas_" + axis] - card["trim_" + axis] == 2 * card["bleed_per_edge"], axis)
        check(rows[11]["value"] * rows[12]["value"] == rows[13]["value"], "Box units")
    print(stem, count, "records verified")
print(len(sources), "distinct source pages")
