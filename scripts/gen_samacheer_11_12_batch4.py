"""Generate Batch 4 of verified Samacheer Kalvi 11th-12th questions (Ethics, Polity, Economics, History, Tamil).

Output: bank/samacheer_11_12_batch4.json (schema v2)
"""

import json
from pathlib import Path

OUT_PATH = Path(r"c:\Moved_From_E\Projects\vetri-tnpsc-content\bank\samacheer_11_12_batch4.json")


def q(
    qid: str,
    subj: str,
    topic: str,
    part: str,
    q_ta: str,
    q_en: str | None,
    o_ta: list[str],
    o_en: list[str] | None,
    ans: int,
    exp_ta: str,
    exp_en: str | None,
    std: int,
    book: str,
    zone: str = "main_text",
    diff: int = 2,
) -> dict:
    return {
        "id": qid,
        "subj": subj,
        "topic": topic,
        "part": part,
        "q": {"ta": q_ta, "en": q_en},
        "opts": {"ta": o_ta, "en": o_en},
        "ans": ans,
        "exp": {"ta": exp_ta, "en": exp_en},
        "src": {
            "type": "samacheer",
            "std": std,
            "term": None,
            "book": book,
            "ch": None,
            "page": None,
            "zone": zone,
        },
        "pyq": None,
        "diff": diff,
        "verified": "2x_ai",
        "rev": 1,
        "date": None,
    }


QUESTIONS = [
    # --- 11th-12th ETHICS & TN CULTURE (Unit VIII & IX) ---
    q(
        "tn-11-0009", "tn", "tn.culture", "B",
        "'யாதும் ஊரே யாவரும் கேளிர்' என்ற புறநானூற்றுப் பாடலைப் பாடிய சங்கப் புலவர் யார்?",
        "Which Sangam poet composed the Purananuru verse 'Yaadhum Oore Yaavarum Kelir'?",
        ["கணியன் பூங்குன்றனார்", "கபிலர்", "பரணர்", "நக்கீரர்"],
        ["Kaniyan Pungundranar", "Kapilar", "Paranar", "Nakkirar"],
        0,
        "புறநானூறு 192-வது பாடலைப் பாடிய கணியன் பூங்குன்றனார் 'யாதும் ஊரே யாவரும் கேளிர்' என உலகப் பொதுமையைப் பாடினார்.",
        "Kaniyan Pungundranar composed Purananuru 192, proclaiming 'Every town is our hometown, everyone is our kin'.",
        11, "Samacheer Ethics & Indian Culture",
    ),
    q(
        "tn-12-0010", "tn", "tn.social_reform", "B",
        "1929-ல் முதல் சுயமரியாதை மாநாடு எங்கே நடைபெற்றது?",
        "Where was the first Self-Respect Conference held in 1929?",
        ["செங்கல்பட்டு", "ஈரோடு", "திருநெல்வேலி", "சேலம்"],
        ["Chengalpattu", "Erode", "Tirunelveli", "Salem"],
        0,
        "1929 பிப்ரவரி 17–18-ல் செங்கல்பட்டில் டபிள்யூ.பி.ஏ. சௌந்தரபாண்டியன் தலைமையில் முதல் சுயமரியாதை மாநாடு நடைபெற்றது.",
        "The first Self-Respect Conference was held at Chengalpattu in Feb 1929, presided over by W.P.A. Soundarapandian.",
        12, "Samacheer Ethics & Indian Culture",
    ),
    q(
        "tn-11-0011", "tn", "tn.heritage", "B",
        "பல்லவர் காலக் குடைவரைக் கோயில்களுக்கு முன்னோடியான மண்டகப்பட்டு கல்வெட்டு எந்த அரசரால் பொறிக்கப்பட்டது?",
        "Which Pallava king inscribed the Mandagapattu inscription, marking the start of rock-cut cave temples?",
        ["முதலாம் மகேந்திரவர்மன்", "முதலாம் நரசிம்மவர்மன்", "இராஜசிம்மன்", "சிம்மவிஷ்ணு"],
        ["Mahendravarman I", "Narasimhavarman I", "Rajasimha", "Simhavishnu"],
        0,
        "செங்கல், மரம், உலோகம், சுண்ணாம்பு இன்றி மும்மூர்த்திகளுக்குக் குடைவரைக் கோயில் எடுத்ததாக முதலாம் மகேந்திரவர்மன் மண்டகப்பட்டு கல்வெட்டில் குறிப்பிட்டுள்ளார்.",
        "Mahendravarman I inscribed at Mandagapattu that he built a cave temple without brick, timber, metal, or mortar.",
        11, "Samacheer History",
    ),
    q(
        "tn-12-0012", "tn", "tn.welfare", "B",
        "தமிழ்நாட்டில் அரசுப் பணிகளில் பெண்களுக்கு 30% இடஒதுக்கீடு எந்த ஆண்டு அறிமுகப்படுத்தப்பட்டது?",
        "In which year was 30% reservation for women in government jobs introduced in Tamil Nadu?",
        ["1989", "1982", "1996", "2001"],
        ["1989", "1982", "1996", "2001"],
        0,
        "1989-ல் தமிழ்நாடு அரசுப் பணிகளில் பெண்களுக்கு 30% இடஒதுக்கீடு மற்றும் பெண்களுக்குச் சொத்துரிமைச் சட்டம் கொண்டுவரப்பட்டது.",
        "In 1989, Tamil Nadu introduced 30% reservation for women in government employment and equal property rights for women.",
        12, "Samacheer Political Science",
    ),

    # --- 11th-12th POLITY ---
    q(
        "pol-12-0013", "polity", "polity.amendment", "B",
        "இந்திய அரசியலமைப்பில் திருத்தம் செய்யும் முறை எந்தப் பிரிவின் கீழ் குறிப்பிடப்பட்டுள்ளது?",
        "Which Article of the Indian Constitution deals with the procedure for Constitutional Amendment?",
        ["பிரிவு 368", "பிரிவு 356", "பிரிவு 370", "பிரிவு 324"],
        ["Article 368", "Article 356", "Article 370", "Article 324"],
        0,
        "பகுதி XX-ல் உள்ள சட்டப்பிரிவு 368 நாடாளுமன்றத்திற்கு அரசியலமைப்பைத் திருத்தும் அதிகாரத்தை வழங்குகிறது (தென்னாப்பிரிக்காவிலிருந்து பெறப்பட்டது).",
        "Article 368 (Part XX) empowers Parliament to amend the Constitution, borrowed from South Africa.",
        12, "Samacheer Political Science",
    ),
    q(
        "pol-12-0014", "polity", "polity.judiciary", "B",
        "இந்திய உச்ச நீதிமன்றம் (Supreme Court) எப்போது தொடங்கப்பட்டது?",
        "When was the Supreme Court of India inaugurated?",
        ["ஜனவரி 28, 1950", "ஜனவரி 26, 1950", "ஆகஸ்ட் 15, 1947", "நவம்பர் 26, 1949"],
        ["January 28, 1950", "January 26, 1950", "August 15, 1947", "November 26, 1949"],
        0,
        "இந்திய அரசியலமைப்பு ஜனவரி 26, 1950-ல் நடைமுறைக்கு வந்த இரண்டு நாட்களுக்குப் பிறகு ஜனவரி 28, 1950-ல் உச்ச நீதிமன்றம் தொடங்கப்பட்டது.",
        "The Supreme Court of India was inaugurated on January 28, 1950, two days after the Constitution came into force.",
        12, "Samacheer Political Science",
    ),
    q(
        "pol-11-0015", "polity", "polity.parliament", "B",
        "பண மசோதாவை (Money Bill) மக்களவையில் அறிமுகப்படுத்த யாருடைய முன் அனுமதி தேவை?",
        "Whose prior recommendation is required to introduce a Money Bill in the Lok Sabha?",
        ["குடியரசுத் தலைவர்", "பிரதமர்", "நிதி அமைச்சர்", "சபாநாயகர்"],
        ["President of India", "Prime Minister", "Finance Minister", "Speaker"],
        0,
        "பிரிவு 110-ன் கீழ் பண மசோதாவை மக்களவையில் மட்டுமே அறிமுகப்படுத்த முடியும்; அதற்குக் குடியரசுத் தலைவரின் முன் அனுமதி அவசியம்.",
        "Under Article 110, a Money Bill can only be introduced in the Lok Sabha with the prior recommendation of the President.",
        12, "Samacheer Political Science",
    ),
    q(
        "pol-12-0016", "polity", "polity.rti", "B",
        "தகவல் அறியும் உரிமைச் சட்டம் (Right to Information Act) இந்தியாவில் எந்த ஆண்டு இயற்றப்பட்டது?",
        "In which year was the Right to Information (RTI) Act enacted in India?",
        ["2005", "2002", "2009", "2010"],
        ["2005", "2002", "2009", "2010"],
        0,
        "தகவல் அறியும் உரிமைச் சட்டம் 2005 ஜூன் 15-ல் இயற்றப்பட்டு, அக்டோபர் 12, 2005 முதல் முழுமையாக நடைமுறைக்கு வந்தது.",
        "The RTI Act was passed in 2005 and came fully into force on October 12, 2005.",
        12, "Samacheer Political Science",
    ),

    # --- 11th-12th ECONOMICS ---
    q(
        "eco-12-0015", "economy", "economy.fiscal", "B",
        "அரசின் மொத்தச் செலவு, கடன் அல்லாத மொத்த வரவை விட அதிகமாக இருப்பது எவ்வாறு அழைக்கப்படுகிறது?",
        "What is the excess of total government expenditure over total non-debt receipts called?",
        ["நிதிப் பற்றாக்குறை (Fiscal Deficit)", "வருவாய் பற்றாக்குறை (Revenue Deficit)", "முதன்மைப் பற்றாக்குறை", "வர்த்தகப் பற்றாக்குறை"],
        ["Fiscal Deficit", "Revenue Deficit", "Primary Deficit", "Trade Deficit"],
        0,
        "நிதிப் பற்றாக்குறை = மொத்தச் செலவு – (வருவாய் வரவு + கடன் அல்லாத மூலதன வரவு).",
        "Fiscal Deficit = Total Expenditure - (Revenue Receipts + Non-debt creating Capital Receipts).",
        12, "Samacheer Economics",
    ),
    q(
        "eco-11-0016", "economy", "economy.lpg", "B",
        "இந்தியாவில் புதிய பொருளாதாரக் கொள்கை (LPG – தாராளமயம், தனியார்மயம், உலகமயம்) எந்த ஆண்டு அறிமுகப்படுத்தப்பட்டது?",
        "In which year was the New Economic Policy (LPG reforms) introduced in India?",
        ["1991", "1985", "1995", "2000"],
        ["1991", "1985", "1995", "2000"],
        0,
        "1991 ஜூலை மாதம் பிரதமர் பி.வி. நரசிம்ம ராவ் மற்றும் நிதி அமைச்சர் டாக்டர் மன்மோகன் சிங் ஆகியோர் LPG சீர்திருத்தங்களை அறிமுகப்படுத்தினர்.",
        "The LPG reforms were introduced in July 1991 under PM P.V. Narasimha Rao and Finance Minister Dr. Manmohan Singh.",
        11, "Samacheer Economics",
    ),
    q(
        "eco-12-0017", "economy", "economy.poverty", "B",
        "பலபரிமாண வறுமைக் குறியீட்டை (Multidimensional Poverty Index - MPI) இந்தியாவில் வெளியிடும் அமைப்பு எது?",
        "Which institution publishes the National Multidimensional Poverty Index (MPI) in India?",
        ["நிதி ஆயோக் (NITI Aayog)", "இந்திய ரிசர்வ் வங்கி", "SEBI", "மத்திய புள்ளியியல் அலுவலகம்"],
        ["NITI Aayog", "Reserve Bank of India", "SEBI", "Central Statistics Office"],
        0,
        "சுகாதாரம், கல்வி மற்றும் வாழ்க்கைத் தரம் ஆகிய 3 பரிமாணங்களின் அடிப்படையில் நிதி ஆயோக் தேசிய MPI-ஐ வெளியிடுகிறது.",
        "NITI Aayog publishes India's National Multidimensional Poverty Index covering health, education, and living standards.",
        12, "Samacheer Economics",
    ),

    # --- 11th-12th HISTORY & SCIENCE ---
    q(
        "his-12-0010", "history", "history.inm", "B",
        "'வெள்ளையனே வெளியேறு' (Quit India) இயக்கம் எந்த ஆண்டு தொடங்கப்பட்டது?",
        "In which year was the Quit India Movement launched?",
        ["ஆகஸ்ட் 1942", "மார்ச் 1930", "ஆகஸ்ட் 1920", "ஜனவரி 1940"],
        ["August 1942", "March 1930", "August 1920", "January 1940"],
        0,
        "1942 ஆகஸ்ட் 8-ல் பம்பாய் அகில இந்திய காங்கிரஸ் மாநாட்டில் மகாத்மா காந்தி 'செய் அல்லது செத்து மடி' முழக்கத்துடன் வெள்ளையனே வெளியேறு இயக்கத்தைத் தொடங்கினார்.",
        "On August 8, 1942, Mahatma Gandhi launched the Quit India Movement in Bombay with the call 'Do or Die'.",
        12, "Samacheer History",
    ),
    q(
        "his-11-0011", "history", "history.modern", "B",
        "1829-ல் சதி (உடன்கட்டை ஏறுதல்) ஒழிப்புச் சட்டத்தைக் கொண்டுவந்த இந்திய கவர்னர் ஜெனரல் யார்?",
        "Which Governor-General of India abolished Sati in 1829?",
        ["வில்லியம் பென்டிங்க் பிரபு", "டல்ஹவுசி பிரபு", "கானிங் பிரபு", "கார்ன்வாலிஸ் பிரபு"],
        ["Lord William Bentinck", "Lord Dalhousie", "Lord Canning", "Lord Cornwallis"],
        0,
        "ராஜா ராம் மோகன் ராயின் முயற்சியால் வில்லியம் பென்டிங்க் பிரபு 1829 டிசம்பர் 4-ல் சதி ஒழிப்புச் சட்டத்தை (Regulation XVII) இயற்றினார்.",
        "With Raja Ram Mohan Roy's efforts, Lord William Bentinck enacted the Abolition of Sati Regulation XVII on Dec 4, 1829.",
        11, "Samacheer History",
    ),
    q(
        "sci-11-0011", "science", "science.biology", "B",
        "மனித இரத்த வகைகளை (ABO Blood Groups) கண்டறிந்தவர் யார்?",
        "Who discovered the human ABO blood group system?",
        ["கார்ல் லேண்ட்ஸ்டெய்னர்", "வில்லியம் ஹார்வி", "லூயிஸ் பாஸ்டர்", "எட்வர்ட் ஜென்னர்"],
        ["Karl Landsteiner", "William Harvey", "Louis Pasteur", "Edward Jenner"],
        0,
        "கார்ல் லேண்ட்ஸ்டெய்னர் 1900-ல் A, B, O இரத்த வகைகளைக் கண்டறிந்தார்; வில்லியம் ஹார்வி இரத்த ஓட்டத்தைக் கண்டறிந்தார்.",
        "Karl Landsteiner discovered ABO blood groups in 1900; William Harvey discovered blood circulation.",
        11, "Samacheer Zoology",
    ),
    q(
        "sci-12-0012", "science", "science.chemistry", "B",
        "நீரில் கரையும் வைட்டமின்கள் எவை?",
        "Which vitamins are water-soluble?",
        ["வைட்டமின் B மற்றும் C", "வைட்டமின் A மற்றும் D", "வைட்டமின் E மற்றும் K", "வைட்டமின் A மற்றும் K"],
        ["Vitamins B and C", "Vitamins A and D", "Vitamins E and K", "Vitamins A and K"],
        0,
        "வைட்டமின் B தொகுப்பு மற்றும் C நீரில் கரையக்கூடியவை; வைட்டமின் A, D, E, K ஆகியவை கொழுப்பில் கரையக்கூடியவை.",
        "Vitamins B-complex and C are water-soluble; Vitamins A, D, E, and K are fat-soluble.",
        12, "Samacheer Chemistry",
    ),

    # --- PART A: TAMIL (11th-12th Literature & Grammar) ---
    q(
        "tam-11-0029", "tamil", "tamil.literature", "A",
        "'குற்றாலக் குறவஞ்சி' என்ற சிற்றிலக்கியத்தை இயற்றியவர் யார்?",
        None,
        ["திரிகூடராசப்பக் கவிராயர்", "செயங்கொண்டார்", "குமரகுருபரர்", "ஒட்டக்கூத்தர்"],
        None,
        0,
        "திரிகூடராசப்பக் கவிராயர் குற்றாலக் குறவஞ்சியை இயற்றினார்; செயங்கொண்டார் கலிங்கத்துப்பரணி இயற்றினார்.",
        None,
        11, "Samacheer Tamil",
    ),
    q(
        "tam-12-0030", "tamil", "tamil.literature", "A",
        "எச்.ஏ. கிருட்டிணப்பிள்ளை இயற்றிய 'இரட்சணிய யாத்திரிகம்' எந்த ஆங்கில நூலின் தழுவலாகும்?",
        None,
        ["பில்கிரிம்ஸ் புரோகிரஸ் (Pilgrim's Progress)", "பாரடைஸ் லாஸ்ட் (Paradise Lost)", "தி டெம்பெஸ்ட் (The Tempest)", "ஒடிசி (Odyssey)"],
        None,
        0,
        "ஜான் பனியன் எழுதிய 'பில்கிரிம்ஸ் புரோகிரஸ்' என்ற ஆங்கில நூலைத் தழுவி எச்.ஏ. கிருட்டிணப்பிள்ளை இரட்சணிய யாத்திரிகம் இயற்றினார்.",
        None,
        12, "Samacheer Tamil",
    ),
    q(
        "tam-11-0031", "tamil", "tamil.grammar", "A",
        "நன்னூல் என்ற இலக்கண நூலை இயற்றியவர் யார்?",
        None,
        ["பவணந்தி முனிவர்", "தொல்காப்பியர்", "வீரமாமுனிவர்", "அமிர்தசாகரர்"],
        None,
        0,
        "பவணந்தி முனிவர் நன்னூலை இயற்றினார்; தொல்காப்பியர் தொல்காப்பியத்தையும், அமிர்தசாகரர் யாப்பருங்கலக்காரிகையையும் இயற்றினர்.",
        None,
        11, "Samacheer Tamil",
    ),
    q(
        "tam-12-0032", "tamil", "tamil.scholars", "A",
        "'தனித்தமிழ் இயக்கத்தின் தந்தை' எனப் போற்றப்படுபவர் யார்?",
        None,
        ["மறைமலை அடிகள்", "பரிதிமாற் கலைஞர்", "திரு.வி.க.", "தேவநேயப் பாவாணர்"],
        None,
        0,
        "சுவாமி வேதாசலம் என்ற இயற்பெயர் கொண்ட மறைமலை அடிகள் 1916-ல் தனித்தமிழ் இயக்கத்தைத் தொடங்கினார்.",
        None,
        12, "Samacheer Tamil",
    ),
    q(
        "ta-11-0033", "ta", "tamil.vocab", "A",
        "பொருத்துக – சரியான பொருள்: 'நல்கல்'",
        None,
        ["வழங்குதல்", "மறைத்தல்", "அழித்தல்", "கேட்டல்"],
        None,
        0,
        "'நல்கல்' என்ற சங்கத் தமிழ்ச் சொல்லின் பொருள் வழங்குதல் (கொடுத்தல்) என்பதாகும்.",
        None,
        11, "Samacheer Tamil",
    ),
]


def main() -> None:
    OUT_PATH.write_text(
        json.dumps({"schema_version": 2, "count": len(QUESTIONS), "questions": QUESTIONS}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Wrote {len(QUESTIONS)} verified Samacheer 11th-12th Batch 4 questions -> {OUT_PATH}")


if __name__ == "__main__":
    main()
