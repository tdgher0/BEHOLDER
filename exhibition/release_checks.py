"""Keep source modules small and reserve space below the Pages limit."""
import os
import re
from pathlib import Path
from subprocess import check_output

SOURCE = {".py", ".ts", ".tsx", ".js", ".mjs", ".css", ".html", ".yml", ".yaml", ".svg", ".cjs"}


def check_modules():
    paths = check_output(["git", "ls-files", "-z"]).decode().split("\0")
    sizes = {p: len(Path(p).read_bytes().splitlines())
             for p in paths if Path(p).suffix in SOURCE}
    failures = {p: n for p, n in sizes.items() if n >= 50}
    if failures:
        raise SystemExit(f"Split modules above 49 lines: {failures}")
    print(f"{len(sizes)} modules checked, longest {max(sizes.values())} lines")


def check_site(root):
    if not (root / "index.html").is_file():
        raise SystemExit("Missing production build")
    sizes = [p.stat().st_size for p in root.rglob("*") if p.is_file()]
    if len(sizes) > 20_000 or max(sizes) > 25 * 1024**2:
        raise SystemExit("Cloudflare Pages Free asset limit exceeded")
    if len(sizes) >= 16_000:
        print("::warning::Cloudflare Pages is at least 80% full")
    size = sum(sizes)
    print(f"Pages build: {size:,} bytes")
    target = os.getenv("CLOUDFLARE_SITE", "")
    if target:
        if not re.fullmatch(r"https://[a-z0-9-]+[.]pages[.]dev", target):
            raise SystemExit("Expected a verified HTTPS pages.dev origin")
        redirect = Path("web/github-redirect")
        redirect.mkdir(exist_ok=True)
        (redirect / "index.html").write_text(
            f'<script>location.replace("{target}/"+location.search+location.hash)</script>'
            f'<a href="{target}/">Open BEHOLDER</a>', encoding="utf8")
        return
    if size >= 950_000_000:
        raise SystemExit("Pages safety threshold reached. Review storage before release.")
    if size >= 700_000_000:
        print("::warning::Gallery exceeds 700 MB. Plan additional hosting capacity.")


if __name__ == "__main__":
    check_modules()
    check_site(Path("web/dist"))
