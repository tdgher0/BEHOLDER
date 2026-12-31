"""Keep source modules small and reserve space below the Pages limit."""
from pathlib import Path
from subprocess import check_output

SOURCE = {".py", ".ts", ".tsx", ".js", ".mjs", ".css", ".html", ".yml", ".yaml"}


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
    size = sum(p.stat().st_size for p in root.rglob("*") if p.is_file())
    print(f"Pages build: {size:,} bytes")
    if size >= 950_000_000:
        raise SystemExit("Pages safety threshold reached. Review storage before release.")
    if size >= 700_000_000:
        print("::warning::Gallery exceeds 700 MB. Plan additional hosting capacity.")


if __name__ == "__main__":
    check_modules()
    check_site(Path("web/dist"))
