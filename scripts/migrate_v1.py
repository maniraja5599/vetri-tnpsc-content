"""Migrate v1 bundled + remote questions into schema v2 JSONL/JSON bank.

Reads:
  - c:\\Moved_From_E\\Projects\\Vetri TNPSC\\assets\\data\\questions.json
  - c:\\Moved_From_E\\Projects\\vetri-tnpsc-content\\content.json
Writes:
  - c:\\Moved_From_E\\Projects\\vetri-tnpsc-content\\bank\\questions_v2.json
"""

import hashlib
import json
import re
from pathlib import Path

BUNDLED_PATH = Path(r"c:\Moved_From_E\Projects\Vetri TNPSC\assets\data\questions.json")
REMOTE_PATH = Path(r"c:\Moved_From_E\Projects\vetri-tnpsc-content\content.json")
OUT_PATH = Path(r"c:\Moved_From_E\Projects\vetri-tnpsc-content\bank\questions_v2.json")

PART_A_SUBJECTS = {"tamil", "ta", "kural"}
PART_C_SUBJECTS = {"aptitude"}


def norm_text(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"^\d+[\.\)]\s*", "", text)
    text = re.sub(r"[^\w\s\u0B80-\u0BFF]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def infer_part(subj: str) -> str:
    if subj in PART_A_SUBJECTS:
        return "A"
    if subj in PART_C_SUBJECTS:
        return "C"
    return "B"


def convert_v1(q: dict, source_tag: str) -> dict:
    subj = q.get("s", "tamil")
    if subj == "ta":
        # Keep 'ta' if it's vocab/comprehension, or normalize consistently
        subj = "ta"
    q_ta = (q.get("q") or "").strip()
    q_en = (q.get("qe") or "").strip() or None
    o_ta = [str(x).strip() for x in (q.get("o") or [])]
    o_en_raw = q.get("oe")
    o_en = [str(x).strip() for x in o_en_raw] if isinstance(o_en_raw, list) and len(o_en_raw) == 4 else None
    exp_ta = (q.get("e") or "").strip()
    exp_en = (q.get("ee") or "").strip() or None

    src_type = "ca" if subj == "ca" else ("pyq" if str(q.get("id", "")).startswith("pyq") else "legacy")

    return {
        "id": str(q["id"]),
        "subj": subj,
        "topic": (q.get("t") or "").strip() or None,
        "part": infer_part(subj),
        "q": {"ta": q_ta, "en": q_en},
        "opts": {"ta": o_ta, "en": o_en},
        "ans": int(q["a"]),
        "exp": {"ta": exp_ta, "en": exp_en},
        "src": {
            "type": src_type,
            "std": None,
            "term": None,
            "book": None,
            "ch": None,
            "page": None,
            "zone": None,
        },
        "pyq": None,
        "diff": 2,
        "verified": "legacy",
        "rev": 1,
        "date": q.get("d"),
    }


def main() -> None:
    bundled = json.loads(BUNDLED_PATH.read_text(encoding="utf-8")).get("questions", [])
    remote = json.loads(REMOTE_PATH.read_text(encoding="utf-8")).get("questions", [])

    seen_ids: set[str] = set()
    seen_hashes: set[str] = set()
    migrated: list[dict] = []
    skipped_dups = 0
    skipped_invalid = 0

    for src_name, items in [("bundled", bundled), ("remote", remote)]:
        for raw in items:
            qid = str(raw.get("id", "")).strip()
            q_ta = (raw.get("q") or "").strip()
            opts = raw.get("o")
            ans = raw.get("a")
            exp = (raw.get("e") or "").strip()

            if not qid or len(q_ta) < 5 or not isinstance(opts, list) or len(opts) != 4:
                skipped_invalid += 1
                continue
            if not isinstance(ans, int) or not (0 <= ans < 4) or len(exp) < 5:
                skipped_invalid += 1
                continue
            if len({str(o).strip() for o in opts}) != 4:
                skipped_invalid += 1
                continue

            norm_hash = hashlib.sha1(norm_text(q_ta).encode("utf-8")).hexdigest()
            if qid in seen_ids or norm_hash in seen_hashes:
                skipped_dups += 1
                continue

            seen_ids.add(qid)
            seen_hashes.add(norm_hash)
            migrated.append(convert_v1(raw, src_name))

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(
        json.dumps({"schema_version": 2, "count": len(migrated), "questions": migrated}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Migrated {len(migrated)} unique questions -> {OUT_PATH}")
    print(f"Skipped duplicates: {skipped_dups} | Skipped invalid: {skipped_invalid}")


if __name__ == "__main__":
    main()
