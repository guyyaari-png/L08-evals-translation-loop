# /// script
# requires-python = ">=3.10"
# dependencies = ["sentence-transformers", "rapidfuzz", "pandas", "matplotlib", "tabulate"]
# ///
"""analyze_debate.py - after the 6 turns: who catches what, and when does the detector break?

Reads scoreboard.csv + bonnie|clyde/keys/rR-<name>.json + bonnie|clyde/turns/rR-<name>-answer.json and writes
debate.png and debate-tables.md (score per turn, precision/recall per agent per round,
catch rate per fake type). Paste the tables into debate.md and answer the reflection questions.

uv run tools/analyze_debate.py
"""
import json
import sys
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from score_turn import score  # noqa: E402


def main():
    sb = pd.read_csv(ROOT / "scoreboard.csv")
    if sb.empty:
        sys.exit("scoreboard.csv is empty - play the game first")
    per_fake = []
    for key_file in sorted(ROOT.glob("*/keys/r*-*.json")):
        ans = key_file.parent.parent / "turns" / f"{key_file.stem}-answer.json"
        if not ans.exists():
            continue
        key = json.loads(key_file.read_text(encoding="utf-8"))
        r = score(key, json.loads(ans.read_text(encoding="utf-8")))
        detector = "clyde" if key["faker"] == "bonnie" else "bonnie"
        for d in r["detail"]:
            per_fake.append({"round": key["round"], "detector": detector, "type": d["type"],
                             "result": d["result"]})
    pf = pd.DataFrame(per_fake)
    # 1. graph
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for det, g in sb.groupby("detector"):
        g = g.sort_values("turn")
        ax.plot(g["round"] + (0.08 if det == "clyde" else -0.08), g["score"], "o-", ms=9,
                label=f"{det} as detector (total {g['score'].sum():.1f}/30)")
    ax.set_xticks([1, 2, 3], ["1 · N=1 crude", "2 · N=3", "3 · N=5 sophisticated"])
    ax.set_xlabel("round (difficulty)")
    ax.set_ylabel("score 0-10")
    ax.set_ylim(-0.5, 10.5)
    ax.grid(alpha=0.3)
    ax.legend()
    ax.set_title("Catch the fake: detector score per turn")
    fig.tight_layout()
    fig.savefig(ROOT / "debate.png", dpi=140)
    # 2. precision / recall
    sb["tp"] = sb["caught"] + sb["half"]
    pr = sb.groupby(["detector", "round"]).agg(TP=("tp", "sum"), FN=("missed", "sum"),
                                                FP=("fp", "sum"), score=("score", "sum"))
    pr["precision"] = pr.TP / (pr.TP + pr.FP)
    pr["recall"] = pr.TP / (pr.TP + pr.FN)
    md = ["# Catch the fake · tables (generated)\n", "![debate](debate.png)\n",
          "## Scoreboard\n", sb.drop(columns=["tp"]).to_markdown(index=False), "",
          "## Precision and recall per detector per round\n",
          "TP = fakes detected (caught or half), FN = missed, FP = false accusations.\n",
          pr.reset_index().to_markdown(index=False, floatfmt=".2f"), ""]
    if not pf.empty:
        t = pf.assign(caught=pf.result.eq("caught"), detected=pf.result.ne("missed")) \
              .groupby("type").agg(n=("result", "size"), detected=("detected", "mean"),
                                   caught=("caught", "mean")).sort_values("caught")
        md += ["## Which fake type is caught least often?\n",
               t.reset_index().to_markdown(index=False, floatfmt=".2f"), "",
               (f"Hardest type: **{t.index[0]}** (caught {t.caught.iloc[0]:.0%} of {t.n.iloc[0]})."
                if t.caught.nunique() > 1 else
                "Every fake type was caught 100%: a ceiling effect, so no type can be called hardest."), ""]
    totals = sb.groupby("detector")["score"].sum()
    fps = sb.groupby("detector")["fp"].sum()
    md.append(f"## Winner\n\n{totals.to_dict()} (false accusations: {fps.to_dict()}). "
              "With 6 turns, the difference cannot be shown to be more than chance (H0).")
    (ROOT / "debate-tables.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    print(f"\nsaved {ROOT / 'debate.png'} and {ROOT / 'debate-tables.md'}")


if __name__ == "__main__":
    main()
