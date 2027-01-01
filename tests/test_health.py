import json
from datetime import datetime, timezone

import pytest

from exhibition import health


def test_missing_timer_is_separate_from_production(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    receipt = tmp_path / "exhibition" / "schedule.json"
    receipt.parent.mkdir()
    receipt.write_text("{}")
    with pytest.raises(ValueError, match="Missing scheduled"):
        health.scheduled()
    today = datetime.now(timezone.utc).date()
    receipt.write_text(json.dumps({"day": today.isoformat(), "run": "123"}))
    health.scheduled()


def test_stale_deployment(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    path = tmp_path / "web/gallery/content/manifest.json"
    path.parent.mkdir(parents=True)
    path.write_text('{"content_version":"new"}')
    responses = {"": b"BEHOLDER", "content/manifest.json": b'{"content_version":"old"}'}
    monkeypatch.setattr(health, "load", responses.__getitem__)
    with pytest.raises(ValueError, match="differs"):
        health.production()
