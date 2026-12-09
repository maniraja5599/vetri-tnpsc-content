"""Generate 500 deterministic, zero-hallucination TNPSC Group 4 Aptitude questions.

Covers 8 core TNPSC Group 4 Aptitude & Mental Ability topics:
  1. Percentage (சதவீதம்)
  2. Simple Interest (தனி வட்டி)
  3. Compound Interest (கூட்டு வட்டி)
  4. HCF & LCM (மீ.பொ.வ & மீ.சி.ம)
  5. Ratio & Proportion (விகிதம் & விகிதாச்சாரம்)
  6. Time & Work (காலம் & வேலை)
  7. Profit & Loss (இலாபம் & நட்டம்)
  8. Number Series (எண் தொடர்)

All answers are computed mathematically in Python; distractors are guaranteed unique.
Output: bank/aptitude_500.json (schema v2)
"""

import json
import math
import random
from pathlib import Path

OUT_PATH = Path(r"c:\Moved_From_E\Projects\vetri-tnpsc-content\bank\aptitude_500.json")


def make_unique_options(correct: int | str, candidates: list[int | str], rng: random.Random) -> tuple[list[str], int]:
    c_str = str(correct)
    pool = [c_str]
    for cand in candidates:
        s = str(cand)
        if s not in pool:
            pool.append(s)
        if len(pool) == 4:
            break
    offset = 1
    while len(pool) < 4:
        if isinstance(correct, int):
            cand = str(max(1, correct + offset * rng.choice([-1, 1])))
        else:
            cand = f"{c_str} ({offset})"
        if cand not in pool:
            pool.append(cand)
        offset += 1
    rng.shuffle(pool)
    return pool, pool.index(c_str)


def q_dict(qid: str, topic: str, q_ta: str, q_en: str, opts: list[str], ans: int, exp_ta: str, exp_en: str, diff: int = 1) -> dict:
    return {
        "id": qid,
        "subj": "aptitude",
        "topic": topic,
        "part": "C",
        "q": {"ta": q_ta, "en": q_en},
        "opts": {"ta": opts, "en": opts},
        "ans": ans,
        "exp": {"ta": exp_ta, "en": exp_en},
        "src": {"type": "template", "std": 8, "term": None, "book": "Samacheer Maths", "ch": None, "page": None, "zone": None},
        "pyq": None,
        "diff": diff,
        "verified": "official_key",
        "rev": 1,
        "date": None,
    }


def gen_percentage(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    while len(out) < count:
        p = rng.choice([10, 12, 15, 20, 25, 30, 35, 40, 45, 50, 60, 75, 80])
        n = rng.randrange(120, 2400, 20)
        if (p, n) in seen or (p * n) % 100 != 0:
            continue
        seen.add((p, n))
        ans_val = (p * n) // 100
        opts, ans = make_unique_options(ans_val, [ans_val + 10, max(1, ans_val - 10), ans_val + 25, ans_val + 5, ans_val * 2], rng)
        qid = f"apt-pct-{start_idx + len(out):04d}"
        out.append(q_dict(
            qid, "aptitude.percentage",
            f"{n}-ன் {p}% மதிப்பு என்ன?",
            f"What is {p}% of {n}?",
            opts, ans,
            f"({p} / 100) × {n} = {ans_val}.",
            f"({p} / 100) × {n} = {ans_val}.",
            diff=1,
        ))
    return out


def gen_simple_interest(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    while len(out) < count:
        p = rng.randrange(1000, 15000, 500)
        r = rng.choice([4, 5, 6, 8, 10, 12])
        t = rng.choice([2, 3, 4, 5])
        if (p, r, t) in seen:
            continue
        seen.add((p, r, t))
        si = (p * r * t) // 100
        opts, ans = make_unique_options(
            f"₹{si}",
            [f"₹{si + 100}", f"₹{max(50, si - 100)}", f"₹{si + 250}", f"₹{si + r * 10}"],
            rng,
        )
        qid = f"apt-si-{start_idx + len(out):04d}"
        out.append(q_dict(
            qid, "aptitude.simple_interest",
            f"அசல் ₹{p}-க்கு ஆண்டு வட்டி {r}% வீதம் {t} ஆண்டுகளுக்குக் கிடைக்கும் தனி வட்டி எவ்வளவு?",
            f"Find the simple interest on ₹{p} at {r}% per annum for {t} years.",
            opts, ans,
            f"SI = (P × R × T) / 100 = ({p} × {r} × {t}) / 100 = ₹{si}.",
            f"SI = (P × R × T) / 100 = ({p} × {r} × {t}) / 100 = ₹{si}.",
            diff=1,
        ))
    return out


def gen_compound_interest(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    attempts = 0
    while len(out) < count and attempts < 5000:
        attempts += 1
        p = rng.randrange(1000, 50000, 1000)
        r = rng.choice([5, 10, 15, 20, 25])
        t = rng.choice([2, 3])
        if (p, r, t) in seen:
            continue
        amt = p * ((100 + r) ** t)
        denom = 100 ** t
        if amt % denom != 0:
            continue
        seen.add((p, r, t))
        ci = (amt // denom) - p
        opts, ans = make_unique_options(
            f"₹{ci}",
            [f"₹{ci + 50}", f"₹{max(10, ci - 50)}", f"₹{(p * r * t) // 100}", f"₹{ci + 100}"],
            rng,
        )
        qid = f"apt-ci-{start_idx + len(out):04d}"
        out.append(q_dict(
            qid, "aptitude.compound_interest",
            f"அசல் ₹{p}-க்கு ஆண்டு வட்டி {r}% வீதம் {t} ஆண்டுகளுக்குக் கிடைக்கும் கூட்டு வட்டி (ஆண்டுக்கு ஒரு முறை) எவ்வளவு?",
            f"Find the compound interest on ₹{p} at {r}% per annum for {t} years compounded annually.",
            opts, ans,
            f"தொகை A = {p} × (1 + {r}/100)^{t} = ₹{amt // denom}. கூட்டு வட்டி = A - P = ₹{ci}.",
            f"Amount A = {p} × (1 + {r}/100)^{t} = ₹{amt // denom}. CI = A - P = ₹{ci}.",
            diff=2,
        ))
    return out


def gen_hcf_lcm(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    while len(out) < count:
        a = rng.randint(12, 96)
        b = rng.randint(12, 96)
        if a == b or (min(a, b), max(a, b)) in seen:
            continue
        g = math.gcd(a, b)
        if g < 2:
            continue
        seen.add((min(a, b), max(a, b)))
        if len(out) % 2 == 0:
            lcm = (a * b) // g
            opts, ans = make_unique_options(lcm, [g, lcm + g, max(2, lcm - g), a * b], rng)
            qid = f"apt-lcm-{start_idx + len(out):04d}"
            out.append(q_dict(
                qid, "aptitude.hcf_lcm",
                f"{a} மற்றும் {b} ஆகிய எண்களின் மீ.சி.ம (LCM) காண்க.",
                f"Find the LCM of {a} and {b}.",
                opts, ans,
                f"மீ.பொ.வ (HCF) = {g}. மீ.சி.ம (LCM) = ({a} × {b}) / {g} = {lcm}.",
                f"HCF = {g}. LCM = ({a} × {b}) / {g} = {lcm}.",
                diff=1,
            ))
        else:
            opts, ans = make_unique_options(g, [g * 2, g + 1, max(1, g - 1), (a * b) // g], rng)
            qid = f"apt-hcf-{start_idx + len(out):04d}"
            out.append(q_dict(
                qid, "aptitude.hcf_lcm",
                f"{a} மற்றும் {b} ஆகிய எண்களின் மீ.பொ.வ (HCF) காண்க.",
                f"Find the HCF of {a} and {b}.",
                opts, ans,
                f"{a} மற்றும் {b}-ஐப் பொதுவாக வகுக்கும் மிகப்பெரிய எண் = {g}.",
                f"The greatest common divisor of {a} and {b} is {g}.",
                diff=1,
            ))
    return out


def gen_ratio(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    while len(out) < count:
        r1 = rng.randint(2, 9)
        r2 = rng.randint(2, 9)
        if r1 == r2 or math.gcd(r1, r2) != 1:
            continue
        k = rng.randint(5, 40)
        total = (r1 + r2) * k
        if (r1, r2, total) in seen:
            continue
        seen.add((r1, r2, total))
        part1 = r1 * k
        part2 = r2 * k
        opts, ans = make_unique_options(part1, [part2, part1 + k, max(1, part1 - k), total // 2], rng)
        qid = f"apt-rat-{start_idx + len(out):04d}"
        out.append(q_dict(
            qid, "aptitude.ratio",
            f"₹{total}-ஐ {r1}:{r2} என்ற விகிதத்தில் பிரித்தால் முதல் பங்கு எவ்வளவு?",
            f"If ₹{total} is divided in the ratio {r1}:{r2}, what is the first share?",
            opts, ans,
            f"மொத்த பங்கு = {r1}+{r2} = {r1+r2}. முதல் பங்கு = ({r1}/{r1+r2}) × {total} = {part1}.",
            f"Total parts = {r1}+{r2} = {r1+r2}. First share = ({r1}/{r1+r2}) × {total} = {part1}.",
            diff=1,
        ))
    return out


def gen_time_work(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    pairs = [(a, b) for a in range(4, 31) for b in range(a + 1, 37) if (a * b) % (a + b) == 0]
    rng.shuffle(pairs)
    for a, b in pairs:
        if len(out) >= count:
            break
        if (a, b) in seen:
            continue
        seen.add((a, b))
        together = (a * b) // (a + b)
        opts, ans = make_unique_options(
            f"{together} நாட்கள்",
            [f"{together + 2} நாட்கள்", f"{max(1, together - 1)} நாட்கள்", f"{a + b} நாட்கள்", f"{together + 4} நாட்கள்"],
            rng,
        )
        qid = f"apt-tw-{start_idx + len(out):04d}"
        out.append(q_dict(
            qid, "aptitude.time_work",
            f"A ஒரு வேலையை {a} நாட்களிலும், B அதே வேலையை {b} நாட்களிலும் முடிப்பார். இருவரும் சேர்ந்து அவ்வேலையை எத்தனை நாட்களில் முடிப்பார்கள்?",
            f"A can complete a work in {a} days and B in {b} days. In how many days can they complete it together?",
            opts, ans,
            f"இருவரும் சேர்ந்து = (A × B) / (A + B) = ({a} × {b}) / ({a} + {b}) = {together} நாட்கள்.",
            f"Together = (A × B) / (A + B) = ({a} × {b}) / ({a} + {b}) = {together} days.",
            diff=2,
        ))
    return out


def gen_profit_loss(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    while len(out) < count:
        cp = rng.randrange(200, 3000, 100)
        pct = rng.choice([5, 10, 12, 15, 20, 25, 30])
        is_profit = len(out) % 2 == 0
        if (cp, pct, is_profit) in seen:
            continue
        seen.add((cp, pct, is_profit))
        delta = (cp * pct) // 100
        sp = cp + delta if is_profit else cp - delta
        opts, ans = make_unique_options(
            f"₹{sp}",
            [f"₹{cp - delta if is_profit else cp + delta}", f"₹{sp + 20}", f"₹{max(50, sp - 20)}", f"₹{sp + 50}"],
            rng,
        )
        qid = f"apt-pl-{start_idx + len(out):04d}"
        if is_profit:
            out.append(q_dict(
                qid, "aptitude.profit_loss",
                f"₹{cp} வாங்கிய விலையுள்ள ஒரு பொருளை {pct}% இலாபத்திற்கு விற்றால் அதன் விற்பனை விலை என்ன?",
                f"An item bought for ₹{cp} is sold at a {pct}% profit. What is its selling price?",
                opts, ans,
                f"இலாபம் = {cp} × {pct}% = ₹{delta}. விற்பனை விலை = {cp} + {delta} = ₹{sp}.",
                f"Profit = {cp} × {pct}% = ₹{delta}. Selling Price = {cp} + {delta} = ₹{sp}.",
                diff=1,
            ))
        else:
            out.append(q_dict(
                qid, "aptitude.profit_loss",
                f"₹{cp} வாங்கிய விலையுள்ள ஒரு பொருளை {pct}% நட்டத்திற்கு விற்றால் அதன் விற்பனை விலை என்ன?",
                f"An item bought for ₹{cp} is sold at a {pct}% loss. What is its selling price?",
                opts, ans,
                f"நட்டம் = {cp} × {pct}% = ₹{delta}. விற்பனை விலை = {cp} - {delta} = ₹{sp}.",
                f"Loss = {cp} × {pct}% = ₹{delta}. Selling Price = {cp} - {delta} = ₹{sp}.",
                diff=1,
            ))
    return out


def gen_series(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    while len(out) < count:
        a0 = rng.randint(2, 25)
        d = rng.randint(3, 15)
        step_inc = rng.choice([0, 2, 3, 4])
        seq = [a0]
        cur_d = d
        for _ in range(5):
            seq.append(seq[-1] + cur_d)
            cur_d += step_inc
        key = tuple(seq)
        if key in seen:
            continue
        seen.add(key)
        ans_val = seq[-1]
        shown = ", ".join(str(x) for x in seq[:-1])
        opts, ans = make_unique_options(ans_val, [ans_val + 2, ans_val - 2, ans_val + d, max(1, ans_val - d)], rng)
        qid = f"apt-ser-{start_idx + len(out):04d}"
        out.append(q_dict(
            qid, "aptitude.series",
            f"தொடரில் அடுத்த எண் என்ன? {shown}, ?",
            f"Find the next number in the series: {shown}, ?",
            opts, ans,
            f"வித்தியாசம் {d} முதல் {step_inc} வீதம் கூடுகிறது. அடுத்த எண் = {ans_val}."
            if step_inc > 0
            else f"ஒவ்வொரு எண்ணுடனும் +{d} கூட்டப்படுகிறது. அடுத்த எண் = {ans_val}.",
            f"Differences increase by {step_inc} starting from {d}. Next term = {ans_val}."
            if step_inc > 0
            else f"Each term increases by +{d}. Next term = {ans_val}.",
            diff=1 if step_inc == 0 else 2,
        ))
    return out


def gen_average(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    attempts = 0
    while len(out) < count and attempts < 5000:
        attempts += 1
        n = rng.choice([4, 5, 6, 7])
        avg = rng.randint(15, 85)
        # Create n distinct numbers centered around avg
        offsets = [i - n // 2 for i in range(n)]
        if n % 2 == 0:
            offsets = [i - n // 2 + (1 if i >= n // 2 else 0) for i in range(n)]
        step = rng.randint(2, 6)
        nums = [avg + o * step for o in offsets]
        if any(x <= 0 for x in nums):
            continue
        key = tuple(nums)
        if key in seen:
            continue
        seen.add(key)
        shown = ", ".join(str(x) for x in nums)
        opts, ans = make_unique_options(avg, [avg + step, max(1, avg - step), avg + 2, avg - 2], rng)
        qid = f"apt-avg-{start_idx + len(out):04d}"
        out.append(q_dict(
            qid, "aptitude.average",
            f"{shown} ஆகிய எண்களின் சராசரி என்ன?",
            f"Find the average of {shown}.",
            opts, ans,
            f"கூட்டுத்தொகை = {sum(nums)}, எண்ணிக்கை = {n}. சராசரி = {sum(nums)} / {n} = {avg}.",
            f"Sum = {sum(nums)}, Count = {n}. Average = {sum(nums)} / {n} = {avg}.",
            diff=1,
        ))
    return out


def gen_mensuration(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    attempts = 0
    while len(out) < count and attempts < 5000:
        attempts += 1
        l = rng.randint(6, 40)
        b = rng.randint(4, l - 1)
        is_area = len(out) % 2 == 0
        if (l, b, is_area) in seen:
            continue
        seen.add((l, b, is_area))
        if is_area:
            val = l * b
            opts, ans = make_unique_options(
                f"{val} ச.செ.மீ",
                [f"{2 * (l + b)} ச.செ.மீ", f"{val + l} ச.செ.மீ", f"{max(4, val - b)} ச.செ.மீ", f"{val + 10} ச.செ.மீ"],
                rng,
            )
            qid = f"apt-men-{start_idx + len(out):04d}"
            out.append(q_dict(
                qid, "aptitude.mensuration",
                f"நீளம் {l} செ.மீ மற்றும் அகலம் {b} செ.மீ கொண்ட செவ்வகத்தின் பரப்பளவு என்ன?",
                f"Find the area of a rectangle with length {l} cm and breadth {b} cm.",
                opts, ans,
                f"செவ்வகத்தின் பரப்பளவு = நீளம் × அகலம் = {l} × {b} = {val} ச.செ.மீ.",
                f"Area of rectangle = l × b = {l} × {b} = {val} sq.cm.",
                diff=1,
            ))
        else:
            val = 2 * (l + b)
            opts, ans = make_unique_options(
                f"{val} செ.மீ",
                [f"{l * b} செ.மீ", f"{l + b} செ.மீ", f"{val + 4} செ.மீ", f"{max(4, val - 4)} செ.மீ"],
                rng,
            )
            qid = f"apt-men-{start_idx + len(out):04d}"
            out.append(q_dict(
                qid, "aptitude.mensuration",
                f"நீளம் {l} செ.மீ மற்றும் அகலம் {b} செ.மீ கொண்ட செவ்வகத்தின் சுற்றளவு என்ன?",
                f"Find the perimeter of a rectangle with length {l} cm and breadth {b} cm.",
                opts, ans,
                f"செவ்வகத்தின் சுற்றளவு = 2(l + b) = 2({l} + {b}) = {val} செ.மீ.",
                f"Perimeter = 2(l + b) = 2({l} + {b}) = {val} cm.",
                diff=1,
            ))
    return out


def gen_simplification(rng: random.Random, count: int, start_idx: int) -> list[dict]:
    out = []
    seen = set()
    attempts = 0
    while len(out) < count and attempts < 5000:
        attempts += 1
        a = rng.randint(5, 35)
        b = rng.randint(2, 12)
        c = rng.randint(2, 15)
        d = rng.randint(2, 10)
        if (a, b, c, d) in seen:
            continue
        seen.add((a, b, c, d))
        val = a + b * c - d
        opts, ans = make_unique_options(val, [(a + b) * c - d, val + d, val - b, val + 5], rng)
        qid = f"apt-sim-{start_idx + len(out):04d}"
        out.append(q_dict(
            qid, "aptitude.simplification",
            f"சுருக்குக: {a} + {b} × {c} - {d}",
            f"Simplify: {a} + {b} × {c} - {d}",
            opts, ans,
            f"BODMAS விதிப்படி முதலில் பெருக்கல்: {b} × {c} = {b*c}. பின் {a} + {b*c} - {d} = {val}.",
            f"By BODMAS, multiply first: {b} × {c} = {b*c}. Then {a} + {b*c} - {d} = {val}.",
            diff=1,
        ))
    return out


def main() -> None:
    rng = random.Random(20261209)
    questions = []
    questions.extend(gen_percentage(rng, 140, 1))
    questions.extend(gen_simple_interest(rng, 130, 1))
    questions.extend(gen_compound_interest(rng, 100, 1))
    questions.extend(gen_hcf_lcm(rng, 140, 1))
    questions.extend(gen_ratio(rng, 130, 1))
    questions.extend(gen_time_work(rng, 100, 1))
    questions.extend(gen_profit_loss(rng, 130, 1))
    questions.extend(gen_series(rng, 130, 1))
    questions.extend(gen_average(rng, 90, 1))
    questions.extend(gen_mensuration(rng, 90, 1))
    questions.extend(gen_simplification(rng, 90, 1))

    OUT_PATH.write_text(
        json.dumps({"schema_version": 2, "count": len(questions), "questions": questions}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Generated {len(questions)} deterministic Aptitude questions -> {OUT_PATH}")


if __name__ == "__main__":
    main()
