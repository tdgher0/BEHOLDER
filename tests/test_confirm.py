import pytest

from exhibition import confirm


def test_timer_requires_matching_receipt(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    directory = tmp_path / "exhibition"
    directory.mkdir()
    (directory / "schedule.json").write_text('{"run":"17"}')
    monkeypatch.setenv("GITHUB_RUN_ID", "18")
    with pytest.raises(ValueError, match="missing receipt"):
        confirm.confirm()


def test_delayed_cloudflare(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    directory = tmp_path / "exhibition"
    directory.mkdir()
    (directory / "schedule.json").write_text('{"run":"18"}')
    monkeypatch.setenv("GITHUB_RUN_ID", "18")
    attempts = []

    def probe():
        attempts.append(True)
        if len(attempts) == 1:
            raise ValueError("Previous release")

    monkeypatch.setattr(confirm, "production", probe)
    monkeypatch.setattr(confirm.time, "sleep", lambda _: None)
    confirm.confirm()
    assert len(attempts) == 2
