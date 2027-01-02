"""A scheduled retry may collect only if this month's verified run was missed."""
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from .rotation import rotate

STAMP = Path("exhibition/schedule.json")


def due(event, today, stamp):
    return event != "schedule" or stamp.get("month") != today[:7]


def main():
    trigger = os.getenv("GITHUB_EVENT_NAME")
    event = "schedule" if os.getenv("GITHUB_WORKFLOW") == "Monthly museum timer" else trigger
    today = datetime.now(timezone.utc).date().isoformat()
    if not due(event, today, json.loads(STAMP.read_bytes())):
        print("Scheduled collection already verified this month. Skipping discovery.")
        return
    rotate()
    for task in ("exhibition.scout", "exhibition --add 60", "exhibition.expand --each 15"):
        subprocess.run([sys.executable, "-m", *task.split()], check=True)
    if event == "schedule":
        stamp = dict(month=today[:7], day=today, trigger=trigger, run=os.environ["GITHUB_RUN_ID"])
        if trigger == "workflow_dispatch":
            payload = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_bytes())
            stamp["tick"] = payload["inputs"]["tick"]
        STAMP.write_text(json.dumps(stamp) + "\n", encoding="utf8")


if __name__ == "__main__":
    main()
