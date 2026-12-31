from unittest.mock import Mock
import pytest
import requests
from exhibition import source, scout


def test_timeout_then_success(monkeypatch):
    get = Mock(side_effect=[requests.ReadTimeout(), Mock(json=lambda: {"ok": True})])
    monkeypatch.setattr(source.requests, "get", get)
    monkeypatch.setattr(source.time, "sleep", Mock())
    assert source.get("https://query.wikidata.org/sparql") == {"ok": True}
    assert get.call_count == 2
    assert get.call_args.kwargs["timeout"] == (8, 65)


def test_retry_only_failed_museum(monkeypatch, tmp_path):
    path = tmp_path / "state.json"
    path.write_text('{"uffizi": 24}')
    monkeypatch.setattr(scout, "Path", lambda _: path)
    monkeypatch.setattr(scout, "MUSEUMS", {"uffizi": "Florence", "prado": "Madrid"})
    monkeypatch.setattr(scout, "inventory", lambda: (set(), set(), []))
    monkeypatch.setattr("exhibition.linked_images.catalogue", lambda _: [])
    discover = Mock(side_effect=[requests.ReadTimeout(), [], []])
    monkeypatch.setattr(scout, "discover", discover)
    scout.run()
    assert [c.args for c in discover.call_args_list] == [
        ("uffizi", 24), ("prado", 0), ("uffizi", 24)]


def test_permanent_error(monkeypatch):
    response = Mock(status_code=403)
    response.raise_for_status.side_effect = requests.HTTPError(response=response)
    get = Mock(return_value=response)
    monkeypatch.setattr(source.requests, "get", get)
    with pytest.raises(requests.HTTPError):
        source.get("https://example.org/")
    get.assert_called_once()


def test_multiple_works_with_limit(monkeypatch):
    from exhibition import inventory
    rows = [({"entity_id": str(i)}, None) for i in range(4)]
    monkeypatch.setattr(inventory, "select", lambda *args: iter(rows))
    used = set()
    assert inventory.collect({}, set(), [], "", used, 3) == rows[:3]
    assert used == {"0", "1", "2"}
