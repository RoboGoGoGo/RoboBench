"""Offline validation: python3 scripts/check_leaderboards.py"""
import datetime
import json
from pathlib import Path
from urllib.parse import urlparse

data = json.loads((Path(__file__).resolve().parents[1] / "data/leaderboards.json").read_text())
assert data["schemaVersion"] == 1
assert datetime.date.fromisoformat(data["reviewedAt"])
assert data["path"] == "/resource/robobench/leaderboards/"
ids, urls = set(), set()
for entry in data["entries"]:
    assert entry["id"] not in ids and entry["url"] not in urls
    ids.add(entry["id"]); urls.add(entry["url"])
    assert entry["kind"] in {"leaderboard", "reference"}
    assert entry["capabilities"] and set(entry["capabilities"]) <= {"manipulation", "household", "navigation", "reasoning", "world-models", "whole-body"}
    assert entry["settings"] and set(entry["settings"]) <= {"physical", "simulation", "vision"}
    for key in ("name", "publisher", "summary", "metrics", "compare"):
        assert isinstance(entry[key], str) and entry[key].strip()
    assert not ({"rank", "score"} & entry.keys())
    for key in ("url", "sourceUrl"):
        url = urlparse(entry[key])
        assert url.hostname and not url.username and not url.password
        assert url.scheme == "https" or (entry["id"] == "calvin" and key == "url" and url.scheme == "http")
print(f"Verified {len(ids)} leaderboard and protocol records; no copied rankings.")
