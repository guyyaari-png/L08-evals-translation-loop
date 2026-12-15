"""game_view.py - one page to watch the whole game: every turn, the text with the fakes
highlighted, the secret key, what the detector found, the score and the hash check.

uv run tools/game_view.py   -> game.html (open it in a browser)
"""
import csv
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def esc(s):
    return html.escape(str(s))


def turn_html(row):
    faker, rnd = row["faker"], row["round"]
    base = ROOT / faker
    text = (base / "turns" / f"r{rnd}-{faker}.md").read_text(encoding="utf-8").strip()
    key = json.loads((base / "keys" / f"r{rnd}-{faker}.json").read_text(encoding="utf-8"))
    ans_f = base / "turns" / f"r{rnd}-{faker}-answer.json"
    answer = json.loads(ans_f.read_text(encoding="utf-8")) if ans_f.exists() else []
    marked = esc(text)
    for f in key["fakes"]:
        marked = marked.replace(esc(f["fake"]), f'<mark title="fake #{f["id"]}">{esc(f["fake"])}</mark>')
    fakes = "".join(
        f"<tr><td>{f['id']}</td><td>{esc(f['type'])}</td><td class='bad'>{esc(f['fake'])}</td>"
        f"<td class='good'>{esc(f['truth'])}</td></tr>" for f in key["fakes"])
    found = "".join(f"<li><b>{esc(a.get('claim', ''))}</b><br>→ {esc(a.get('correction', ''))}</li>"
                    for a in answer)
    ok = "✅ hash verified" if row["hash_verified"] == "yes" else f"⚠️ hash: {esc(row['hash_verified'])}"
    return f"""<section>
<h2>Round {rnd} · turn {row['turn']} · 🎭 {faker} fakes, 🔍 {row['detector']} detects</h2>
<div class="meta">Topic: <b>{esc(row['topic'])}</b> · N = {row['N']} fakes ·
caught {row['caught']}, half {row['half']}, missed {row['missed']}, false accusations {row['fp']} ·
<span class="score">score {row['score']} / 10</span> · {ok}</div>
<h3>The text (fakes highlighted)</h3><div class="text">{marked}</div>
<details open><summary>🔒 The secret key: what was faked and the truth</summary>
<table><tr><th>#</th><th>type</th><th>fake (in the text)</th><th>truth</th></tr>{fakes}</table></details>
<details open><summary>🔍 What {row['detector']} found</summary><ol>{found}</ol></details>
</section>"""


def main():
    rows = list(csv.DictReader((ROOT / "scoreboard.csv").open(encoding="utf-8")))
    totals = {}
    for r in rows:
        totals[r["detector"]] = totals.get(r["detector"], 0) + float(r["score"])
    summary = " · ".join(f"{k}: <b>{v:g}</b> / 30" for k, v in totals.items())
    page = f"""<!doctype html><html><meta charset="utf-8"><title>Catch the fake · the game</title>
<style>
body{{font-family:system-ui,sans-serif;max-width:980px;margin:24px auto;padding:0 16px;color:#222}}
section{{border:1px solid #ddd;border-radius:10px;padding:8px 18px 14px;margin:22px 0}}
h2{{font-size:19px}} .meta{{color:#444;margin-bottom:8px}} .score{{font-weight:bold;color:#176}}
.text{{background:#fafafa;border-radius:8px;padding:10px 14px;line-height:1.7}}
mark{{background:#ffe08a;padding:1px 2px;border-radius:3px}}
table{{border-collapse:collapse;width:100%;margin:8px 0}} td,th{{border:1px solid #ddd;padding:6px;vertical-align:top;font-size:14px}}
.bad{{color:#a33}} .good{{color:#262}} summary{{cursor:pointer;font-weight:bold;margin:10px 0 4px}}
li{{margin:6px 0;font-size:14px}}
</style><body>
<h1>Catch the fake 🎭🔍 · bonnie vs clyde</h1>
<p>3 rounds × 2 turns. The faker writes a text with N planted fakes and locks the key with a hash;
the detector finds them; <code>score_turn.py</code> scores. Final (as detector): {summary}</p>
<p><img src="debate.png" style="max-width:100%"></p>
{''.join(turn_html(r) for r in rows)}
</body></html>"""
    (ROOT / "game.html").write_text(page, encoding="utf-8")
    print(f"saved {ROOT / 'game.html'}")


if __name__ == "__main__":
    main()
