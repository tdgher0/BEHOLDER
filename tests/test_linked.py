from copy import deepcopy
import pytest
from exhibition.linked_data import ENTITIES
from exhibition.linked_images import sources
from exhibition.linked_story import compose
from exhibition.painting import painting
from exhibition.rights import international
from exhibition.source import PD
from exhibition.world import draft


def claim(value):
    return {"rank": "normal", "mainsnak": {"datavalue": {"value": value}}}


def entity(name, **props):
    return {"labels": {"en": {"value": name}},
            "claims": {p: [claim(v)] for p, v in props.items()}}


def test_generated_claims(monkeypatch):
    work = entity("Winter", P195="Q540668", P170="Q2", P31="Q3305213", P18="Winter.jpg",
                  P571={"time": "+1850-01-01", "precision": 9})
    artist = entity("Example Painter", P31="Q5", P570="+1855-02-01", P1066="Q3", P800="Q4")
    for k, v in enumerate([work, artist, entity("Example Teacher"), entity("Summer")], 1):
        monkeypatch.setitem(ENTITIES, f"Q{k}", v)
    x = compose("Q1", painting("Q1"))
    assert "Example Teacher taught" in x["story"] and "Summer" in x["detail"]
    x.update(source=x["references"][0], revision="version", page="file", image="img", rights=PD)
    key = "linked:Q1"
    r, kind, prompt, options = draft(key, x)
    r.update(sources=sources(x, "now"), detail_index=x["detail_index"])
    im = dict(source_page_url="file", creator=x["artist"], source_revision="version",
              source_file_url="img", license_url=PD, license="Public-domain")
    row = dict(entity_id=key, reveal=r, image=im, tags=["painting", kind], verified_at="now",
               question=prompt, correct_option_id="a",
               options=[dict(id=k, text=v) for k, v in zip("abcd", options)])
    international(row, x)
    with pytest.raises(ValueError):
        international(row, dict(x, revision="changed"))
    altered = deepcopy(row)
    altered["reveal"]["detail"] = "Unsupported"
    with pytest.raises(ValueError):
        international(altered, x)
    artist["claims"].pop("P800")
    assert compose("Q1", painting("Q1")) is None
    work["claims"]["P31"] = [claim("Q125191")]
    assert painting("Q1") is None
