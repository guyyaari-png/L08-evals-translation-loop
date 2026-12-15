"""keyhash.py - the lock that stops the faker from moving the target.

uv run tools/keyhash.py FILE
    -> prints the SHA-256 of the file (the faker sends this BEFORE the text)
uv run tools/keyhash.py --verify FILE EXPECTED_HASH --round R --turn T
    -> the detector recomputes the hash of the key it received after scoring.
       Writes yes/no into the hash_verified column of scoreboard.csv.
       Mismatch = the faker changed the key = the turn is disqualified (score 0, appeal to human).
"""
import argparse
import csv
import hashlib
from pathlib import Path

SCOREBOARD = Path(__file__).resolve().parent.parent / "scoreboard.csv"


def sha256(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def verify(path, expected, rnd, turn):
    actual = sha256(path)
    ok = actual == expected.strip().lower()
    rows = list(csv.DictReader(SCOREBOARD.open(encoding="utf-8")))
    fields = list(rows[0].keys()) if rows else None
    hit = False
    for r in rows:
        if r["round"] == str(rnd) and r["turn"] == str(turn):
            r["hash_verified"] = "yes" if ok else "no"
            if not ok:
                r["score"] = "0"
                r["appeal"] = "hash mismatch - turn disqualified, human referee decides"
            hit = True
    if hit:
        with SCOREBOARD.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
    print(f"expected {expected.strip()}\nactual   {actual}\n"
          + ("MATCH - key is the one committed before the answer" if ok
             else "MISMATCH - the key was changed after commitment: turn disqualified"))
    if not hit:
        print(f"(no scoreboard row for round {rnd} turn {turn} yet)")
    return ok


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file")
    p.add_argument("--verify", metavar="EXPECTED_HASH")
    p.add_argument("--round", type=int)
    p.add_argument("--turn", type=int)
    a = p.parse_args()
    if a.verify:
        verify(a.file, a.verify, a.round, a.turn)
    else:
        print(sha256(a.file))


if __name__ == "__main__":
    main()
