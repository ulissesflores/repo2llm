<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="repo2llm: עץ תיקיות ותוכן הקבצים, כטקסט אחד בסדר קבוע. ‎0 תלויות; בתיקיית הדוגמה ‎9 קבצים בדיסק, ‎5 בפלט." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

**פקודה אחת הופכת מאגר קוד לטקסט אחד שמודל שפה גדול יכול לקרוא: עץ התיקיות ואחריו תוכן הקבצים שהכללים משאירים, בעזרת הספרייה הסטנדרטית של Python בלבד.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18343437-0f766e)](https://doi.org/10.5281/zenodo.18343437)
![קוד: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![תלויות: ‎0](https://img.shields.io/badge/dependencies-0-0f766e)
![בדיקות: 30](https://img.shields.io/badge/tests-30_passing-0f766e)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18565/badge)](https://www.bestpractices.dev/projects/18565)

</div>

> [!IMPORTANT]
> **ממצא.** בתיקיית הדוגמה [`examples/demo-project`](examples/demo-project), **5 מתוך 9 הקבצים** מגיעים לפלט; כללי ברירת המחדל
> מדלגים על האחרים, וקובץ נתונים שומר רק את שורותיו הראשונות. הטקסט הוא אפוא מבחר ולא עותק מלא של התיקייה.
> ההתנהגות על מאגר אמיתי לא נמדדה.

> [!WARNING]
> **זה לא סורק סודות.** קובץ `.pem` מודפס כברירת מחדל, `.llmignore` עצמו מודפס,
> והכלי עוקב אחר קישור סמלי לקובץ מחוץ לתיקייה: רשמו קבצים פרטיים ב-`.llmignore` וקראו את הפלט לפני שאתם מדביקים אותו. אם מפנים את הפלט לתוך התיקייה הנסרקת
> (`> context.txt`), הכלי משמיט את הקובץ הזה. גרסה 0.1.8 אינה משמיטה אותו, ודרך צינור (`| tee context.txt`) אף גרסה אינה יכולה: במקרה כזה
> כתבו את הפלט מחוץ לתיקייה, או הוסיפו את שם הקובץ ל-`.llmignore`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="‎0 חבילות צד שלישי שהכלי מייבא; כל ‎4 הייבואים שלו מהספרייה הסטנדרטית; 3.10+ גרסת Python הוותיקה ביותר שמריצה את הכלי; גרסאות ‎3.8 ו-3.9‎ נכשלות בייבוא; ‎5/‎9 קבצים מהדוגמה שמגיעים לפלט; כללי ברירת המחדל מדלגים על השאר; ‎10/‎30 שורות של קובץ הנתונים בפלט; חמישה סוגי נתונים ויומן שומרים לכל היותר ‎10" src="assets/brand/cards-he-light.svg" width="100%">
</picture>

<div dir="rtl">

**מאמר:** אין. `repo2llm` הוא תוכנה, לא ליווי של מחקר; הרשומה שאפשר לצטט היא ה-DOI של Zenodo, תחת [ציטוט](#ציטוט).

`repo2llm` סורק תיקיית פרויקט, מדפיס עץ תיקיות שמצויר בתווי מסגרת ואחריו את תוכן כל קובץ שנשמר, הכול בטקסט אחד, ללוח או לשיחה עם מודל שפה גדול.

## מה המאגר הזה תורם

1. **טקסט אחד, בסדר שחוזר על עצמו.** קודם העץ, אחר כך כל קובץ שנשמר תחת כותרת `FILE: <נתיב יחסי>`. העץ מפרט תיקיות לפני קבצים והתוכן מפרט את קבצי התיקייה לפני תת-התיקיות שלה, כל חלק ממוין לפי שם: הסדר חוזר על עצמו, אבל אינו זהה בשני החלקים. הפלט של תיקיית הדוגמה זהה בית אחר בית בכל גרסת Python מ-3.10 עד 3.15 שמריצה את הכלי.
2. **ברירות מחדל שאפשר לקרוא.** ‎18 שמות תיקיות, ‎7 שמות קבצים ו-‎26 סיומות מדולגים, וכך גם קבצים ותיקיות מוסתרים (חוץ מ-`.llmignore` ו-`.llmignore.example`, שמודפסים); קבצים מ-‎5 סוגי נתונים ויומנים (`.csv`, `.log`, `.tsv`, `.jsonl`, `.sql`) שומרים לכל היותר את ‎10 השורות הראשונות. קובץ `.llmignore` בתיקייה הנסרקת מוסיף כללים.
3. **מספרים שנבנים מחדש.** `python3 scripts/measure_demo.py` מייצר מחדש את `data/demo-measurements.json`, `python3 assets/brand/make_brand.py` מצייר מחדש את האיורים ממנו, ו-30 בדיקות בודקות את האיורים, את המספרים הראשיים, את הפלט הצפוי שלמטה ואת המבנה של כל תרגום. הן אינן בודקות כל משפט.

</div>

<div dir="rtl">

## הדגמת הפעולה

</div>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/demo-dark.gif">
  <img alt="הקלטת מסוף: 24 השורות הראשונות של מה ש-python3 src/contextizer.py examples/demo-project מדפיס, ואחריהן ספירת השורות והבתים של הפלט כולו מ-wc" src="assets/demo/demo-light.gif" width="760">
</picture>
</p>

<div dir="rtl">

## במבט אחד

| | |
|---|---|
| הרצה | קובץ אחד, `src/contextizer.py`; ספרייה סטנדרטית בלבד (‎4 ייבואים: `argparse`, `os`, `pathlib`, `sys`) |
| Python | 3.10 עד 3.15 (‎8 מפרשים נוסו, 3.8 עד 3.15); ‎3.8 ו-3.9‎ נכשלים בייבוא |
| קלט | כל תיקייה מקומית |
| פלט | עץ תיקיות ואחריו כל קובץ שנשמר תחת כותרת `FILE:`, בפלט הסטנדרטי |
| כללי ברירת מחדל | ‎18 שמות תיקיות, ‎7 שמות קבצים, ‎26 סיומות, קבצים ותיקיות מוסתרים (חוץ מ-`.llmignore` והדוגמה שלו) |
| קיצור | ‎5 סוגי קבצים שומרים לכל היותר ‎10 שורות; הודעת החיתוך מודפסת גם לקובץ קצר יותר |
| הגדרות | `.llmignore` אופציונלי בתיקייה הנסרקת |
| בדיקות | 30 (`python3 -m pytest -q`) |

## התחלה מהירה

</div>

```bash
git clone https://github.com/ulissesflores/repo2llm.git
cd repo2llm
python3 src/contextizer.py examples/demo-project
```

<div dir="rtl">

הפלט הצפוי, ‎42 השורות הראשונות מתוך ‎75 (השאר מדפיס את שלושת הקבצים הנוספים שנכללו):

</div>

```text
PROJECT STRUCTURE:
==================
Root: demo-project
├── data
│   └── events.csv
├── docs
│   └── notes.md
├── src
│   ├── greet.js
│   └── index.js
└── README.md


PROJECT FILE CONTENTS:

================================================================================
FILE: README.md
================================================================================

# demo-project

A tiny project that shows what repo2llm prints and what it leaves out.


================================================================================
FILE: data/events.csv
================================================================================

[NOTE: File truncated to first 10 lines]

id,event,value
1,page_view,37
2,page_view,74
3,page_view,10
4,page_view,47
5,page_view,84
6,page_view,20
7,page_view,57
8,page_view,94
9,page_view,30

... [REMAINING CONTENT HIDDEN] ...
```

<div dir="rtl">

כדי לסרוק פרויקט משלכם, העבירו את הנתיב שלו וכתבו את הפלט מחוץ לו; ללוח, העבירו בצינור (`| pbcopy` ב-macOS):

</div>

```bash
python3 src/contextizer.py /path/to/project > /tmp/context.txt
```

<div dir="rtl">

### `.llmignore`

צרו קובץ `.llmignore` בשורש הפרויקט שאתם סורקים. התחביר מינימלי בכוונה, ו-`.llmignore.example` משמש תבנית:

- `name/` מתעלם מתיקייה לפי שמה, בכל עומק;
- `*.ext` מתעלם מסיומת, שנכתבת באותיות קטנות ועם נקודה אחת (`*.KEY` ו-`*.tar.zz` לא תואמים דבר);
- `filename` מתעלם משם קובץ מדויק, בכל עומק; אין תו כללי בשם (`secret-*.txt` תואם רק קובץ שנקרא כך ממש), ונתיב כמו `conf/creds.json` אינו תואם דבר.

</div>

```txt
# directories, by name
dist/
# extensions
*.pem
*.key
# exact file names
context.txt
```

<div dir="rtl">

## תוצאות

כל קובץ בתיקיית הדוגמה, נמדד ב-2026-12-22 (`tests/test_brand_numbers.py` בודק כל שורה מול התיקייה):

| קובץ | בתים | בפלט |
|---|---:|---|
| `.editorconfig` | ‎12 | ✗ מדולג: קובץ מוסתר |
| `README.md` | ‎87 | ✓ נכלל |
| `coverage/summary.txt` | ‎1,891 | ✗ מדולג: שם תיקייה שמתעלמים ממנו |
| `data/events.csv` | ‎468 | ✓ נכלל, קוצר ל-‎10 שורות |
| `docs/diagram.svg` | ‎184 | ✗ מדולג: סיומת שמתעלמים ממנה |
| `docs/notes.md` | ‎87 | ✓ נכלל |
| `node_modules/left-pad/index.js` | ‎2,477 | ✗ מדולג: שם תיקייה שמתעלמים ממנו |
| `src/greet.js` | ‎179 | ✓ נכלל |
| `src/index.js` | ‎166 | ✓ נכלל |

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="תיקיית הדוגמה: בתים בדיסק מול בתים בפלט: כל הקבצים בתיקיית הדוגמה ‎5,551; קבצים שמגיעים לפלט, לפני החיתוך ‎987; הפלט עצמו, עם העץ והמפרידים ‎1,915" src="assets/brand/chart-he-light.svg" width="100%">
</picture>

<div dir="rtl">

הפלט (‎1,915 בתים) קטן מהתיקייה (‎5,551 בתים), כי ארבעת הקבצים המדולגים והשורות שנחתכו מקובץ הנתונים נשארים בחוץ, וגדול מהקבצים שהוא מדפיס לפני החיתוך (‎987 בתים), כי הוא מוסיף את העץ וכותרת לכל קובץ. איך זה מתרחב למאגר אמיתי לא נמדד כאן.

## מה נטען ומה לא

| נטען (ונבדק) | לא נטען |
|---|---|
| הכלי מדפיס עץ ואחריו כל קובץ שנשמר, בסדר שחוזר על עצמו; בתיקיית הדוגמה הפלט זהה בית אחר בית ב-Python 3.10 עד 3.15 | פלט זהה במערכות הפעלה או במערכות קבצים אחרות (נמדד רק macOS), או אותו סדר בעץ ובתוכן |
| הכלי מייבא ‎0 חבילות מחוץ לספרייה הסטנדרטית | שהוא נטול פגמים: 30 הבדיקות בודקות את הדוגמאות שהן כוללות |
| הוא רץ על Python 3.10 עד 3.15 ונכשל בייבוא בגרסאות ‎3.8 ו-3.9‎ (מתוארך 2026-12-23, `data/frozen-measurements.json`) | תמיכה ב-Python ישן מ-3.10 |
| קבצים ותיקיות מוסתרים (חוץ מ-`.llmignore` והדוגמה שלו), שמות וסיומות שברשימה מדולגים, וכך גם מה שכללי `.llmignore` מציינים; קובץ הנתונים שומר ‎10 שורות; קישור לתיקייה מופיע בשמו בלבד (גרסה 0.1.8 נכנסת אליו בבניית העץ, וקישורים מעגליים עלולים לתקוע אותה) | זיהוי סודות, ספירת טוקנים, קריאת `.gitignore`, תווים כלליים בשמות ב-`.llmignore`, כללי סיומת עם אותיות גדולות או יותר מנקודה אחת, הגבלת קישורים סמליים לתיקייה (קישור לקובץ מחוץ לתיקייה מודפס), מגבלת גודל לקבצים מחוץ לסוגים החתוכים, או הודעת חיתוך נכונה לקובץ קצר: קובץ `.pem` מודפס אלא אם רושמים אותו |
| כשהפלט מופנה לתוך התיקייה הנסרקת, הקובץ מושמט מהעץ ומהתוכן, בכל המפרשים שנמדדו ([ADR 0002](docs/adr/0002-output-safety-self-inclusion.md)) | אותו הדבר דרך צינור (`\| tee`), שבו הקובץ מודפס, או בגרסה 0.1.8, שמדפיסה אותו; הפתרונות עם `.llmignore` ועם פלט מחוץ לתיקייה נבדקו ועובדים |
| גדלי תיקיית הדוגמה והפלט שלה | מהירות, זיכרון או גודל פלט במאגר אמיתי, או כל השוואה לכלים אחרים |

## שלמות

למאגר הזה אין שרשרת גיבובים ואין מניפסט חתום, והוא אינו טוען שיש. מה אפשר לבדוק בעצמכם:

</div>

```bash
python3 scripts/measure_demo.py      # rewrites data/demo-measurements.json
python3 assets/brand/make_brand.py   # redraws assets/brand/*.svg and facts.json
git status --short assets data       # prints nothing when the committed art and data are current
python3 -m pytest -q                 # 30 tests (pip install pytest)
```

<div dir="rtl">

- גרסאות Python ובדיקת ההפניה הן רשומה מתוארכת, `data/frozen-measurements.json` (macOS, arm64, 2026-12-23). `python3 scripts/freeze_measurements.py` מדפיס רשומה באותו מבנה למחשב שלכם (נדרשים `uv` והמפרשים; `--write` מחליף את הקובץ שבמאגר).
- רשומת התוכנה בארכיון היא ה-DOI של Zenodo, תחת [ציטוט](#ציטוט).

## מבנה

</div>

```text
src/contextizer.py               the tool: one file, standard library only
examples/demo-project/           the folder behind the file-count, truncation and output-size numbers
scripts/measure_demo.py          measures the tool on the demo folder -> data/demo-measurements.json
scripts/freeze_measurements.py   dated record of Python versions and of the redirect probe
data/                            measurement files and the list of Zenodo records
assets/brand/                    README art drawn by code (make_brand.py) and the laboratory mark
assets/demo/                     terminal recordings of the demo run
tests/                           behaviour of the tool and the README numbers
docs/adr/                        architecture decisions
docs/community/                  contributing and conduct texts in four more languages
.github/                         CI, CodeQL, Scorecard, Dependabot, issue and pull request templates
```

<div dir="rtl">

## לתרום, אבטחה, רישיון

[איך לתרום](docs/community/CONTRIBUTING.he.md) · [קוד התנהגות](docs/community/CODE_OF_CONDUCT.he.md) · [SECURITY.md](SECURITY.md) (באנגלית; דווחו על פגיעויות באופן פרטי) · הקוד והאיורים של ה-README תחת [Apache-2.0](LICENSE); ראו את [`NOTICE`](NOTICE) לגבי סימן המעבדה, ששמור.

## קרדיט

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

[דף הפרויקט](https://ulissesflores.com/he/repositorios/repo2llm)

<div dir="rtl">

## ציטוט

</div>

```bibtex
@software{flores_2026_repo2llm,
  author       = {Flores, Carlos Ulisses},
  title        = {repo2llm},
  year         = {2026},
  version      = {0.1.8},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.18343437},
  url          = {https://doi.org/10.5281/zenodo.18343437}
}
```

<div dir="rtl">

ה-DOI שלמעלה הוא DOI המושג של repo2llm: הוא תמיד מוביל לרשומת Zenodo האחרונה. שתי רשומות Zenodo מסומנות `v0.1.1` וכותרתן "LLM Contextizer", השם הקודם של הפרויקט (`10.5281/zenodo.18343438` והחדשה `10.5281/zenodo.18343563`, [רשימת הרשומות](data/zenodo-records-2026-12-22.json), נקראה ב-2026-12-22); אף רשומה אינה נושאת את גרסת המאגר, 0.1.8, שאותה מציינים [`CITATION.cff`](CITATION.cff) ו-[`codemeta.json`](codemeta.json).

## מקורות

- החלטות ארכיטקטורה: [0001, אפס תלויות](docs/adr/0001-zero-dependencies.md); [0002, בטיחות הפלט](docs/adr/0002-output-safety-self-inclusion.md); [0003, קובצי קהילה](docs/adr/0003-community-health-files-and-a-private-conduct-channel.md); [0004, איורי ה-README וחמש שפות](docs/adr/0004-readme-art-and-five-languages.md).
- התיעוד של Python: [`os.walk`](https://docs.python.org/3/library/os.html#os.walk) ו-[`pathlib`](https://docs.python.org/3/library/pathlib.html), הפונקציה והמודול שבהם הכלי עובר על תיקייה.

</div>
