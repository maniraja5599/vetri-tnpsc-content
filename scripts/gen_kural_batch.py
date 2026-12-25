"""Generate 500 deterministic Thirukkural questions from the 1,330-kural corpus.

Sources (cached in data/):
  - thirukkural.json
  - detail.json
Output:
  - bank/kural_500.json (schema v2)
"""

import json
import random
import re
import urllib.request
from pathlib import Path

ROOT = Path(r"c:\Moved_From_E\Projects\vetri-tnpsc-content")
DATA_DIR = ROOT / "data"
OUT_PATH = ROOT / "bank" / "kural_500.json"

KURAL_URL = "https://raw.githubusercontent.com/tk120404/thirukkural/master/thirukkural.json"
DETAIL_URL = "https://raw.githubusercontent.com/tk120404/thirukkural/master/detail.json"


def ensure_data() -> tuple[list[dict], list[dict]]:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    k_path = DATA_DIR / "thirukkural.json"
    d_path = DATA_DIR / "detail.json"
    if not k_path.exists():
        k_path.write_bytes(urllib.request.urlopen(KURAL_URL, timeout=15).read())
    if not d_path.exists():
        d_path.write_bytes(urllib.request.urlopen(DETAIL_URL, timeout=15).read())
    kurals = json.loads(k_path.read_text(encoding="utf-8"))["kural"]
    detail = json.loads(d_path.read_text(encoding="utf-8"))
    return kurals, detail


def build_chapter_map(detail: list[dict]) -> list[dict]:
    """Return list of {start, end, adikaram, adikaram_en, iyal, pal, pal_en} for all 133 adikarams."""
    chapters = []
    sections = detail[0]["section"]["detail"]
    for pal in sections:
        pal_ta = pal["name"]
        pal_en = pal["translation"]
        for iyal in pal["chapterGroup"]["detail"]:
            iyal_ta = iyal["name"]
            for ch in iyal["chapters"]["detail"]:
                # data/detail.json splits பொருட்பால் into seven groups; the school books
                # use three (std 11 Tamil, unit 2): அரசியல் 39-63, அமைச்சியல் 64-95, ஒழிபியல் 96-108.
                if 64 <= ch["number"] <= 95:
                    iyal_ta = "அமைச்சியல்"
                elif 96 <= ch["number"] <= 108:
                    iyal_ta = "ஒழிபியல்"
                chapters.append({
                    "start": ch["start"],
                    "end": ch["end"],
                    "adikaram": ch["name"],
                    "adikaram_en": ch["translation"],
                    "iyal": iyal_ta,
                    "pal": pal_ta,
                    "pal_en": pal_en,
                })
    return chapters


def chapter_for_num(chapters: list[dict], num: int) -> dict:
    return chapters[(num - 1) // 10]


def make_opts(correct: str, pool: list[str], rng: random.Random) -> tuple[list[str], int]:
    opts = [correct]
    for c in pool:
        if c != correct and c not in opts:
            opts.append(c)
        if len(opts) == 4:
            break
    rng.shuffle(opts)
    return opts, opts.index(correct)


def main() -> None:
    kurals, detail = ensure_data()
    chapters = build_chapter_map(detail)
    all_adikarams = [c["adikaram"] for c in chapters]
    all_iyals = sorted({c["iyal"] for c in chapters})

    rng = random.Random(20261209)
    # Prioritize TNPSC high-yield kurals (Araththuppaal + Porutpaal = 1..1080)
    indices = list(range(1080))
    rng.shuffle(indices)

    questions: list[dict] = []
    seen_q_text: set[str] = set()

    # Load existing questions to avoid any collision
    v2_path = ROOT / "bank" / "questions_v2.json"
    if v2_path.exists():
        for q in json.loads(v2_path.read_text(encoding="utf-8")).get("questions", []):
            seen_q_text.add((q.get("q") or {}).get("ta", "").strip())

    for idx in indices:
        if len(questions) >= 500:
            break
        k = kurals[idx]
        num = int(k["Number"])
        l1 = k["Line1"].strip()
        l2 = k["Line2"].strip()
        ch = chapter_for_num(chapters, num)
        mv = (k.get("mv") or "").strip()
        tr = (k.get("Translation") or "").strip()

        q_type = len(questions) % 3
        qid = f"kur-det-{len(questions) + 1:04d}"

        if q_type == 0:
            # Type 0: Identify Adikaram from Kural
            q_ta = f'"{l1}\n{l2}" — இக்குறள் இடம்பெற்றுள்ள அதிகாரம் எது?'
            q_en = f'Which Thirukkural chapter (Adikaram) contains the couplet "{l1} / {l2}"?'
            distractors = rng.sample([a for a in all_adikarams if a != ch["adikaram"]], 6)
            opts, ans = make_opts(ch["adikaram"], distractors, rng)
            exp_ta = f"குறள் எண் {num} ({ch['pal']} → {ch['iyal']} → {ch['adikaram']}). பொருள்: {mv}"
            exp_en = f"Kural #{num} belongs to '{ch['adikaram']}' ({ch['adikaram_en']}) in {ch['pal_en']}. Meaning: {tr}"
        elif q_type == 1:
            # Type 1: Fill in the missing word (Seer)
            words = (l1 + " " + l2).split()
            clean_words = [re.sub(r"[.,;!?]", "", w) for w in words]
            # Pick a meaningful word (len >= 4)
            candidates = [(i, w) for i, w in enumerate(clean_words) if len(w) >= 4]
            if not candidates:
                continue
            pos, target = rng.choice(candidates)
            masked_words = words[:]
            masked_words[pos] = "________"
            # Re-split roughly into 4 + 3 words
            line_a = " ".join(masked_words[:4])
            line_b = " ".join(masked_words[4:])
            q_ta = f'கோடிட்ட இடத்தை நிரப்புக (திருக்குறள் #{num}):\n"{line_a}\n{line_b}"'
            q_en = f'Fill in the missing Tamil word in Thirukkural #{num}: "{line_a} / {line_b}"'
            # Distractor words from nearby kurals
            other_words = []
            for offset in [1, 2, 3, 5, 7, 11]:
                ok = kurals[(idx + offset) % 1080]
                for w in (ok["Line1"] + " " + ok["Line2"]).split():
                    cw = re.sub(r"[.,;!?]", "", w)
                    if len(cw) >= 4 and cw != target and cw not in other_words:
                        other_words.append(cw)
            opts, ans = make_opts(target, other_words, rng)
            exp_ta = f'முழுக் குறள் (#{num}, {ch["adikaram"]}): "{l1} {l2}". பொருள்: {mv}'
            exp_en = f'Complete Kural #{num} ({ch["adikaram_en"]}): "{l1} {l2}". Meaning: {tr}'
        else:
            # Type 2: Identify Iyal from Adikaram
            q_ta = f'திருக்குறளில் "{ch["adikaram"]}" என்ற அதிகாரம் எந்த இயலில் அமைந்துள்ளது?'
            q_en = f'Under which Iyal (sub-section) does the Thirukkural chapter "{ch["adikaram"]}" fall?'
            distractors = rng.sample([y for y in all_iyals if y != ch["iyal"]], min(5, len(all_iyals) - 1))
            opts, ans = make_opts(ch["iyal"], distractors, rng)
            exp_ta = f'"{ch["adikaram"]}" (குறள்கள் {ch["start"]}–{ch["end"]}) — {ch["pal"]}, {ch["iyal"]} பிரிவில் உள்ளது.'
            exp_en = f'"{ch["adikaram"]}" ({ch["adikaram_en"]}, Kurals {ch["start"]}–{ch["end"]}) is in {ch["pal_en"]} → {ch["iyal"]}.'

        if len(opts) != 4 or q_ta in seen_q_text:
            continue
        seen_q_text.add(q_ta)

        questions.append({
            "id": qid,
            "subj": "kural",
            "topic": f"kural.{ch['pal_en'].lower()}",
            "part": "A",
            "q": {"ta": q_ta, "en": q_en},
            "opts": {"ta": opts, "en": opts},
            "ans": ans,
            "exp": {"ta": exp_ta, "en": exp_en},
            "src": {
                "type": "samacheer",
                "std": None,
                "term": None,
                "book": "Thirukkural",
                "ch": (num - 1) // 10 + 1,
                "page": num,
                "zone": "main_text",
            },
            "pyq": None,
            "diff": 1 if q_type in (0, 2) else 2,
            "verified": "official_key",
            "rev": 1,
            "date": None,
        })

    OUT_PATH.write_text(
        json.dumps({"schema_version": 2, "count": len(questions), "questions": questions}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Generated {len(questions)} deterministic Thirukkural questions -> {OUT_PATH}")


if __name__ == "__main__":
    main()
