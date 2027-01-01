"""Check exact Python versions against PyPI release metadata."""
import json
import re
from pathlib import Path
from urllib.request import urlopen


def scan():
    pins = Path(__file__).with_name("requirements.txt").read_text().splitlines()
    findings = []
    for pin in pins:
        if not re.fullmatch(r"[A-Za-z0-9._-]+==[A-Za-z0-9.]+", pin):
            raise ValueError("Expected a pinned release")
        name, version = pin.split("==")
        url = f"https://pypi.org/pypi/{name}/{version}/json"
        with urlopen(url, timeout=30) as response:
            records = json.load(response)["vulnerabilities"]
        findings.extend((pin, item["id"]) for item in records if not item.get("withdrawn"))
    print(f"Checked {len(pins)} Python pins", findings)
    affected = ("pillow==13.0.0", "GHSA-rr9w-vmjp-9cg9")
    if affected in findings:
        sources = Path("exhibition").glob("*.py")
        if not any("ImageMath" in p.read_text("utf8") for p in sources if p.name != "advisories.py"):
            print("::warning::Pillow GHSA-rr9w-vmjp-9cg9 open. ImageMath unused. See SECURITY.md.")
            findings.remove(affected)
    if findings:
        raise SystemExit(1)


if __name__ == "__main__":
    scan()
