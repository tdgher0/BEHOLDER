"""Report only verified records. Missing citizenship stays unknown."""
import json
import os
import re
from collections import Counter
from pathlib import Path
from subprocess import check_output

from .linked_data import label, one
from .rotation import RESET_AT, ROOT


def dimensions(row):
    reveal = row["reveal"]
    date = re.fullmatch(r"(\d{3,4})", reveal.get("date") or "")
    century = str((int(date[1]) + 99) // 100) if date else None
    q = (row.get("entity_id") or "").removeprefix("linked:")
    country = one(one(q, "P170"), "P27")
    credit = row["image"]["attribution"].rstrip(".").removesuffix(", CC0")
    return [credit.rpartition(". ")[2], reveal["creator"], label(country) or country, century]


def report(rows):
    if not (dest := os.getenv("GITHUB_STEP_SUMMARY")):
        return
    before = json.loads(check_output(["git", "show", f"HEAD:{ROOT.as_posix()}/manifest.json"]))
    old = {i for pack in before["packs"] for i in pack["ids"]}
    ids = {row["id"] for row in rows}
    files = [p for p in ROOT.rglob("*") if p.is_file()]
    stats = Path(os.environ["RUNNER_TEMP"]) / "skips.txt"
    headings = ["Credit institution", "Artist", "Single citizenship (P27)", "Century (exact years)"]
    groups = [Counter(column) for column in zip(*map(dimensions, rows))]
    if stats.exists():
        headings.append("Linked candidate skips across searches")
        groups.append(Counter(stats.read_text().splitlines()))
    with open(dest, "a", encoding="utf8") as out:
        print(f"## {len(ids)} works / +{len(ids-old)} / -{len(old-ids)}", file=out)
        print(f"{len(files)} of {RESET_AT} content files before rotation,", file=out)
        print(f"{sum(p.stat().st_size for p in files)/1e6:.1f} MB", file=out)
        for heading, counts in zip(headings, groups):
            print(f"\n<details><summary>{heading}</summary>\n", file=out)
            for value, count in counts.most_common():
                safe = re.sub(r"[^\w &.,'()-]", " ", value or "Unknown")
                print(f"- {safe} ({count})", file=out)
            print("\n</details>", file=out)
