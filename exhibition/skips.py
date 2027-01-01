import os
from pathlib import Path


def skip(reason, count=1):
    if temp := os.getenv("RUNNER_TEMP"):
        with (Path(temp) / "skips.txt").open("a", encoding="utf8") as log:
            log.write((reason + "\n") * count)
