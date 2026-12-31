import json
from pathlib import Path
from .linked_data import fetch, label, one, values, year

ARCHIVE = json.loads(Path(__file__).with_name("artist_archive.json").read_bytes())
ARTISTS = "African artists"
COUNTRY_IDS = {"South Africa": "Q258", "Mauritius": "Q1027", "Egypt": "Q79"}


def artist_matches(person, countries):
    birth = one(person, "P19")
    return (one(person, "P31") == "Q5"
            and bool(countries.intersection(values(person, "P27"))
                     .intersection(values(birth, "P17"))))


def check_archive(item, info):
    artist = item["creator"]
    fetch([artist])
    fetch([one(artist, "P19")])
    return (artist_matches(artist, {COUNTRY_IDS[item["country"]]})
            and sorted(label(artist).split()) == sorted(item["artist"].split())
            and year(artist, "P570") == item["died"] <= 1955
            and 0 < year(artist, "P569") < int(item["date"][:4]) <= min(1929, item["died"])
            and info.get("sha1") == item["revision"]
            and not info["extmetadata"].get("Restrictions", {}).get("value"))


def creator_query(countries):
    ids = " ".join("wd:" + c for c in sorted(countries))
    return f"""SELECT DISTINCT ?w WHERE {{
        VALUES ?country {{ {ids} }}
        ?artist wdt:P27 ?country; wdt:P570 ?death .
        ?w wdt:P170 ?artist; wdt:P31 wd:Q3305213; wdt:P18 ?image;
           wdt:P195 ?museum; wdt:P571 ?made .
        FILTER(YEAR(?death)<1956 && YEAR(?made)<1930)
    }} ORDER BY ?w"""
