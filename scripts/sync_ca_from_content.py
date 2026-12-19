"""Sync any missing Current Affairs (s == 'ca') questions from content.json into bank/ca_synced.json (schema v2)."""

import json
from pathlib import Path

ROOT = Path(r"c:\Moved_From_E\Projects\vetri-tnpsc-content")
CONTENT_PATH = ROOT / "content.json"
BANK_DIR = ROOT / "bank"
OUT_PATH = BANK_DIR / "ca_synced.json"


def convert_ca(item: dict) -> dict:
    return {
        "id": item["id"],
        "subj": "ca",
        "topic": item.get("t") or "நடப்பு நிகழ்வுகள்",
        "part": "B",
        "q": {
            "ta": (item.get("q") or "").strip(),
            "en": (item.get("qe") or "").strip() or None,
        },
        "opts": {
            "ta": [str(x).strip() for x in item.get("o", [])],
            "en": [str(x).strip() for x in item.get("oe", [])] if item.get("oe") else None,
        },
        "ans": int(item.get("a", 0)),
        "exp": {
            "ta": (item.get("e") or "").strip() or None,
            "en": (item.get("ee") or "").strip() or None,
        },
        "src": {
            "type": "ca",
            "std": None,
            "term": None,
            "book": None,
            "ch": None,
            "page": None,
            "zone": None,
        },
        "pyq": None,
        "diff": 2,
        "verified": "auto-synced",
        "rev": 1,
        "date": item.get("d"),
    }


def main() -> None:
    existing_ids: set[str] = set()
    for path in sorted(BANK_DIR.glob("*.json")):
        if path.name == OUT_PATH.name:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for q in data.get("questions", []):
            if q.get("id"):
                existing_ids.add(q["id"])

    content = json.loads(CONTENT_PATH.read_text(encoding="utf-8"))
    synced: list[dict] = []
    for item in content.get("questions", []):
        if item.get("s") == "ca" and item.get("id") and item["id"] not in existing_ids:
            synced.append(convert_ca(item))

    synced.sort(key=lambda x: x["id"])
    payload = {
        "schema_version": 2,
        "count": len(synced),
        "questions": synced,
    }
    OUT_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Synced {len(synced)} missing CA questions from content.json -> {OUT_PATH}")


if __name__ == "__main__":
    main()
