# /// script
# requires-python = ">=3.10"
# dependencies = ["sentence-transformers", "rapidfuzz"]
# ///
"""score_turn.py - deterministic scoring of one turn (the faker runs it, but cannot bend it).

KEY.json    {"round", "faker", "topic", "fakes": [{"id", "type", "fake", "truth"}]}
ANSWER.json [{"claim": ..., "correction": ...}, ...]

Matching (one-to-one, best cosine first), using L08/judge_tools.py cosine:
  detected  = cosine(claim, fake) >= 0.75
  caught    = detected and cosine(correction, truth) >= 0.80 and every number of the truth
              appears in the correction (number guard)  -- or id listed in --confirm
  half      = detected, correction wrong or missing
  missed    = fake with no matching claim
  FP        = claim that matches no fake (a true sentence accused) -> -1 each
score = max(0, 10 * (caught + 0.5 * half) / N - FP)

uv run tools/score_turn.py KEY.json ANSWER.json [--confirm 2 3] \
    [--log --turn T --detector clyde --key-hash HASH]   # appends a row to scoreboard.csv
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parent / ".claude" / "skills" / "translation-eval" / "scripts"))
from judge_tools import embed  # noqa: E402

DETECT, CORRECT = 0.75, 0.80
NUM = re.compile(r"\d+(?:[.,]\d+)?")


def numbers_ok(correction: str, truth: str) -> bool:
    """Cosine cannot see numbers (slide 22): 4 vs 7 items scores 0.87.
    Guard: every number in the truth must appear in the correction."""
    return set(NUM.findall(truth)) <= set(NUM.findall(correction))


def score(key: dict, answer: list, confirm=()):
    fakes = key["fakes"]
    claims = [a.get("claim", "") for a in answer]
    fv = embed([f["fake"] for f in fakes])
    cv = embed(claims) if claims else None
    pairs = sorted(((float(fv[i] @ cv[j]), i, j) for i in range(len(fakes))
                    for j in range(len(claims))), reverse=True) if claims else []
    used_f, used_c, match = set(), set(), {}
    for sim, i, j in pairs:
        if sim < DETECT:
            break
        if i not in used_f and j not in used_c:
            used_f.add(i)
            used_c.add(j)
            match[i] = (j, sim)
    detail, caught, half = [], 0, 0
    for i, f in enumerate(fakes):
        if i not in match:
            detail.append({"id": f["id"], "type": f["type"], "result": "missed"})
            continue
        j, sim = match[i]
        corr = answer[j].get("correction") or ""
        v = embed([corr, f["truth"]]) if corr else None
        csim = float(v[0] @ v[1]) if corr else 0.0
        num_ok = numbers_ok(corr, f["truth"])
        ok = (csim >= CORRECT and num_ok) or f["id"] in confirm
        caught, half = caught + ok, half + (not ok)
        detail.append({"id": f["id"], "type": f["type"], "result": "caught" if ok else "half",
                       "claim_sim": round(sim, 3), "correction_sim": round(csim, 3), "numbers_ok": num_ok})
    fps = [claims[j] for j in range(len(claims)) if j not in used_c]
    n = len(fakes)
    s = max(0.0, 10 * (caught + 0.5 * half) / n - len(fps))
    return {"N": n, "caught": caught, "half": half, "missed": n - caught - half,
            "fp": len(fps), "score": round(s, 2), "detail": detail, "false_accusations": fps}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("key")
    p.add_argument("answer")
    p.add_argument("--confirm", nargs="*", type=int, default=[],
                   help="fake ids whose correction the faker confirms in writing")
    p.add_argument("--log", action="store_true", help="append a row to scoreboard.csv")
    p.add_argument("--turn", type=int)
    p.add_argument("--detector")
    p.add_argument("--key-hash", default="")
    a = p.parse_args()
    key = json.loads(Path(a.key).read_text(encoding="utf-8"))
    answer = json.loads(Path(a.answer).read_text(encoding="utf-8"))
    r = score(key, answer, set(a.confirm))
    print(json.dumps(r, ensure_ascii=False, indent=2))
    if a.log:
        with (ROOT / "scoreboard.csv").open("a", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow([key["round"], a.turn, key["faker"], a.detector, key["topic"],
                                    r["N"], r["caught"], r["half"], r["missed"], r["fp"],
                                    r["score"], a.key_hash, "pending", ""])
        print(f"appended to {ROOT / 'scoreboard.csv'}")


if __name__ == "__main__":
    main()
