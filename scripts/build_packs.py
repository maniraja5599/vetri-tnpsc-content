"""Build sharded gzipped question packs and manifest.json from bank/*.json.

Reads:
  - bank/*.json (every *.json file in bank/)
Writes:
  - packs/<subj>-v1.json.gz
  - manifest.json
"""

import gzip
import hashlib
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

# Relative to this file, so it also works on GitHub (Linux).
ROOT = Path(__file__).resolve().parent.parent
BANK_DIR = ROOT / "bank"
PACKS_DIR = ROOT / "packs"
MANIFEST_PATH = ROOT / "manifest.json"


def load_bank() -> list[dict]:
    all_qs: list[dict] = []
    seen_ids: set[str] = set()
    for path in sorted(BANK_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for q in data.get("questions", []):
            qid = q.get("id")
            if qid and qid not in seen_ids:
                seen_ids.add(qid)
                all_qs.append(q)
    return all_qs


def main() -> None:
    questions = load_bank()
    if not questions:
        # Stop before the old packs are deleted.
        raise SystemExit(f"No questions found in {BANK_DIR}")
    by_subj: dict[str, list[dict]] = defaultdict(list)
    for q in questions:
        by_subj[q["subj"]].append(q)

    PACKS_DIR.mkdir(parents=True, exist_ok=True)
    # Clean old packs before writing
    for old in PACKS_DIR.glob("*.json.gz"):
        old.unlink()

    packs_meta: list[dict] = []
    for subj in sorted(by_subj.keys()):
        items = sorted(by_subj[subj], key=lambda x: x["id"])
        payload = json.dumps({"subj": subj, "count": len(items), "questions": items}, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        gz_bytes = gzip.compress(payload, compresslevel=9)
        sha = hashlib.sha256(gz_bytes).hexdigest()
        short_hash = sha[:8]
        filename = f"{subj}-{short_hash}.json.gz"
        (PACKS_DIR / filename).write_bytes(gz_bytes)
        packs_meta.append({
            "id": subj,
            "file": f"packs/{filename}",
            "count": len(items),
            "bytes_gz": len(gz_bytes),
            "bytes_raw": len(payload),
            "sha256": sha,
            "priority": "core" if subj in {"tamil", "ta", "kural", "polity", "history", "aptitude"} else "standard",
        })

    manifest = {
        "version": 2,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_questions": len(questions),
        "packs": packs_meta,
        "deleted_ids": [],
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Built {len(packs_meta)} packs totaling {len(questions)} questions -> {MANIFEST_PATH}")
    for p in packs_meta:
        print(f"  {p['file']}: {p['count']} Qs ({p['bytes_gz']} bytes gz)")


if __name__ == "__main__":
    main()
