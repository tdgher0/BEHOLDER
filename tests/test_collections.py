from exhibition.collections_api import ARCHIVE, RECORDS, eligible
from exhibition.world import draft


def test_museum_catalogue():
    assert len({r["museum"] for r in RECORDS}) >= 8
    for item in RECORDS + ARCHIVE:
        reveal, kind, prompt, answers = draft("collection:" + item["id"], item)
        assert kind == "narrative" and len(set(answers)) == 4
        assert reveal["story"] != reveal["detail"] and prompt.endswith("?")
        assert item["source"].startswith("https://")


def test_missing_or_restricted_image_fails_closed():
    assert not eligible({})
    info = dict(mime="image/jpeg", width=800, height=1200,
                descriptionurl="https://commons.wikimedia.org/wiki/File:Example.jpg",
                url="https://upload.wikimedia.org/wikipedia/commons/example.jpg",
                thumburl="https://thumb.wikimedia.org/wikipedia/commons/thumb/example.jpg",
                extmetadata={"License": {"value": "pd"}, "Copyrighted": {"value": "False"}})
    assert eligible(info)
    assert not eligible(dict(info, mime="image/png"))
    info["extmetadata"]["Copyrighted"]["value"] = "True"
    assert not eligible(info)


def test_unstructured_classification_is_rejected():
    from exhibition.rijks import parse
    assert parse({'classified_as': ['painting', {'notation': ['painting']}]}) is None
