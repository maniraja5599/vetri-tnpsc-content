"""Validate all schema v2 question banks in bank/*.json."""

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

# Relative to this file, so it also works on GitHub (Linux).
BANK_DIR = Path(__file__).resolve().parent.parent / "bank"
VALID_SUBJ = {
    "tamil", "ta", "kural", "history", "polity",
    "geography", "science", "economy", "tn", "aptitude", "ca",
}
VALID_PARTS = {"A", "B", "C"}


def norm_text(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"^\d+[\.\)]\s*", "", text)
    text = re.sub(r"[^\w\s\u0B80-\u0BFF]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def main() -> int:
    seen_ids: dict[str, str] = {}
    seen_hashes: dict[str, str] = {}
    errors: list[str] = []
    subj_counts: Counter[str] = Counter()
    part_counts: Counter[str] = Counter()

    for path in sorted(BANK_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for q in data.get("questions", []):
            qid = q.get("id", "")
            if not qid or qid in seen_ids:
                errors.append(f"[{path.name}] Invalid or duplicate id '{qid}'")
                continue
            seen_ids[qid] = path.name

            subj = q.get("subj")
            part = q.get("part")
            if subj not in VALID_SUBJ:
                errors.append(f"[{qid}] Invalid subj '{subj}'")
            if part not in VALID_PARTS:
                errors.append(f"[{qid}] Invalid part '{part}'")

            q_ta = ((q.get("q") or {}).get("ta") or "").strip()
            if len(q_ta) < 5:
                errors.append(f"[{qid}] Missing/short Tamil question")

            o_ta = (q.get("opts") or {}).get("ta")
            if not isinstance(o_ta, list) or len(o_ta) != 4:
                errors.append(f"[{qid}] opts.ta must have 4 items")
            elif len({str(x).strip() for x in o_ta}) != 4:
                errors.append(f"[{qid}] Duplicate options in opts.ta: {o_ta}")

            o_en = (q.get("opts") or {}).get("en")
            if o_en is not None:
                if not isinstance(o_en, list) or len(o_en) != 4 or len({str(x).strip() for x in o_en}) != 4:
                    errors.append(f"[{qid}] Invalid/duplicate opts.en: {o_en}")

            ans = q.get("ans")
            if not isinstance(ans, int) or not (0 <= ans < 4):
                errors.append(f"[{qid}] Invalid ans '{ans}'")

            exp_ta = ((q.get("exp") or {}).get("ta") or "").strip()
            if len(exp_ta) < 5:
                errors.append(f"[{qid}] Missing/short Tamil explanation")

            h = hashlib.sha1(norm_text(q_ta).encode("utf-8")).hexdigest()
            if h in seen_hashes:
                errors.append(f"[{qid}] Duplicate question text of '{seen_hashes[h]}'")
            else:
                seen_hashes[h] = qid

            subj_counts[subj] += 1
            part_counts[part] += 1

    if not seen_ids:
        errors.append(f"No questions found in {BANK_DIR}")

    print(f"Total v2 questions: {len(seen_ids)}")
    print(f"By part: {dict(sorted(part_counts.items()))}")
    print(f"By subject: {dict(sorted(subj_counts.items()))}")
    print(f"Errors: {len(errors)}")
    for e in errors[:25]:
        print("  ERR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
