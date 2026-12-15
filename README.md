# L08 · Evals: מעגל התרגום ושופט סמנטי (שיעורי בית, חלק 1 · בונוס)

**קוד קבוצה:** `guyy1444` · **הגשה:** יחיד · **קורס:** AI, שיעור 08 · **מרצה:** רמי

> **זה חלק הבונוס.** ההגשה העיקרית, משחק "תפוס את הזיוף" (חלק 2), נמצאת במאגר נפרד: https://github.com/guyyaari-png/L08-catch-the-fake

> **הערה על עבודת יחיד:** ביצעתי את שיעורי הבית לבד. לכן את תפקידי ה"נהג" וה"נווט" מילאתי בעצמי, ובחלק 1 התיוג האנושי נעשה על ידי מדרג אחד בלבד: אחוז ההסכמה בין שני מדרגים (`human_b.csv`) לא נמדד, וזה מצוין כמגבלה ב־`evals.md`.

## מה יש כאן

| | קובץ |
|---|---|
| **התרגול בכיתה**: 12 השלבים ונקודות הבקרה, כולל מעגל דרך סוכני משנה וניסוי זליגה | [`practice.md`](practice.md) |
| **חלק 1 · הניסוי המורחב**: מעגל תרגום, רעש, שופט, מטריצות בלבול, סף cosine, שני מבחני A/B, ביקורת 10/90 | [`evals.md`](evals.md) |
| **חלק 2 · המשחק** (ההגשה העיקרית) | מאגר נפרד: https://github.com/guyyaari-png/L08-catch-the-fake |
| הכול כ־Skill של Claude Code | [`.claude/skills/translation-eval/SKILL.md`](.claude/skills/translation-eval/SKILL.md) |

## מבנה

```text
L08/
├── README.md · evals.md · practice.md
├── .claude/
│   ├── agents/        translator-fr|he|en.md · judge.md
│   └── skills/translation-eval/
│       ├── SKILL.md
│       └── scripts/   noise · judge_tools · run_loop · claude_call · plot · human · label_server
│                      evaluate_judges · ab_test · rejudge
├── versions/          A/ · B/ (הנחיות המתרגמים) · judge.md (מחוון השופט)
├── texts/             t1..t6.txt (t5 בעברית)
├── runs/              log-A|B|pilot.jsonl (כל טקסט ביניים), failed-*.jsonl, התיוג שנפסל
└── results/           A.csv · B.csv · A-judge-haiku.csv · pilot.csv · human_a|b.csv
                       noise-A|B.png · confusion.md|png · threshold.png · ab.md
```

## איך מריצים מחדש

דרוש `uv` ו־Claude Code. בתוך Claude Code, בתיקייה הזו: `/translation-eval all`. או ידנית:

```bash
uv run .claude/skills/translation-eval/scripts/run_loop.py --version A
```
```bash
uv run .claude/skills/translation-eval/scripts/plot.py results/A.csv results/noise-A.png
```
```bash
uv run .claude/skills/translation-eval/scripts/label_server.py results/human_a.csv
```
```bash
uv run .claude/skills/translation-eval/scripts/evaluate_judges.py --results results/A.csv --human results/human_a.csv results/human_b.csv --extra results/A-judge-haiku.csv
```
```bash
uv run .claude/skills/translation-eval/scripts/ab_test.py results/A.csv results/B.csv --out results/ab.md
```

כל ההרצות משתמשות בזרעים קבועים (42, 43, 44 לרעש, 0 למבחן הפרמוטציה). ההרצה ממשיכה מאיפה שעצרה. עלות מלאה: כ־$4.

## שקיפות

הקוד, הסוכנים וה־Skill נבנו עם Claude Code. כל הקריאות למודלים אמיתיות ומתועדות ב־`runs/`. התיוג האנושי נעשה על ידי בלבד, בדף עיוור. פירוט מלא בסוף `evals.md`.
