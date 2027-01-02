import pytest

from exhibition import reconcile
from exhibition.rights import require


def detail(title):
    return f"Another work by A is \u201c{title}\u201d. Compare the gestures."


def test_recheck_after_rename(monkeypatch):
    row = {"reveal": {"detail": detail("Old")}}

    def check(candidate, record):
        require(candidate["reveal"]["detail"] == record["detail"], "text")
        require(record["rights"], "rights")

    monkeypatch.setattr(reconcile, "international", check)
    record = dict(detail=detail("New"), rights=True)
    assert reconcile.reconcile(row, record)["reveal"]["detail"] == detail("New")
    assert row["reveal"]["detail"] == detail("Old")
    assert reconcile.reconcile(row, dict(record, rights=False)) is None
    assert reconcile.reconcile(row, dict(record, detail=detail("New") + "!")) is None
    assert reconcile.reconcile(row, None) is None


def test_network_failure_stops_release(monkeypatch):
    def unavailable(*args):
        raise TimeoutError

    monkeypatch.setattr(reconcile, "international", unavailable)
    with pytest.raises(TimeoutError):
        reconcile.reconcile({}, {"detail": detail("New")})
