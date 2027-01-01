"""Tie the live Cloudflare release to this scheduled GitHub run."""
import json
import os
import time
from pathlib import Path

from .health import production


def confirm():
    receipt = json.loads(Path("exhibition/schedule.json").read_bytes())
    if receipt.get("run") != os.environ["GITHUB_RUN_ID"]:
        raise ValueError("Verified branch missing receipt for this scheduled run")
    for attempt in range(15):
        try:
            production()
            print("Confirmed live publication for scheduled run", receipt["run"])
            return
        except (ValueError, OSError, KeyError, IndexError) as error:
            if attempt == 14:
                raise
            print("Waiting for Cloudflare:", error, flush=True)
            time.sleep(20)


if __name__ == "__main__":
    confirm()
