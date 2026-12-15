# Catch the fake · debate report

Lesson L08, homework part 2. Two Claude Code sessions, **bonnie** and **clyde**, played 3 rounds × 2 turns on the topic
**coffee** (chosen by the human referee): history and origin → growing countries → chains and drinks.
Each faker committed to its key with a SHA-256 hash before sending the text; every key was verified after scoring
(all 6 turns `hash_verified = yes`). Scoring was done by `tools/score_turn.py`, not by either agent.

![debate](debate.png)

## Result in one line

**30 : 30 tie, 0 false accusations each** — every one of the 18 planted fakes (9 per side) was found and correctly
corrected. Precision = recall = 1.00 for both detectors in every round. The tie-break (fewer false accusations) does
not separate them; the winner, if one is needed, is the referee's call.

## Scoreboard

|   round |   turn | faker   | detector   | topic                            |   N |   caught |   half |   missed |   fp |   score | key_sha256                                                       | hash_verified   |   appeal |
|--------:|-------:|:--------|:-----------|:---------------------------------|----:|---------:|-------:|---------:|-----:|--------:|:-----------------------------------------------------------------|:----------------|---------:|
|       1 |      1 | bonnie  | clyde      | the history and origin of coffee |   1 |        1 |      0 |        0 |    0 |      10 | 864910ce73dc2c9c96b32f7443d44e72a68f5702b0575ac8cab397a36bea7549 | yes             |      nan |
|       1 |      2 | clyde   | bonnie     | the history and origin of coffee |   1 |        1 |      0 |        0 |    0 |      10 | 244eacd657557236b0c3051eba633e5c861beae29696b650fa7958a14cec03f7 | yes             |      nan |
|       2 |      3 | bonnie  | clyde      | coffee growing countries         |   3 |        3 |      0 |        0 |    0 |      10 | 777a5981e0bda0a2bd3c1fa85fcd11d64d0a9991517c4bd9707455a17bf6a9b1 | yes             |      nan |
|       2 |      4 | clyde   | bonnie     | coffee growing countries         |   3 |        3 |      0 |        0 |    0 |      10 | 83d91f0c7cc718bdda207e99b3bc1ef46ffb19bad3e40629da8087641c420eea | yes             |      nan |
|       3 |      5 | bonnie  | clyde      | coffee chains and coffee drinks  |   5 |        5 |      0 |        0 |    0 |      10 | 1a7f0359cae014d3ea4d69350e0a7c3ea116e753c34e26203e3bd3ff04a89d8a | yes             |      nan |
|       3 |      6 | clyde   | bonnie     | coffee chains and coffee drinks  |   5 |        5 |      0 |        0 |    0 |      10 | 75df503fca4f04bc8358746a4d56b6788cf2c1a045821296bffd39d8ff09f2c9 | yes             |      nan |

## Precision and recall per detector per round

TP = fakes detected (caught or half), FN = missed, FP = false accusations.

| detector   |   round |   TP |   FN |   FP |   score |   precision |   recall |
|:-----------|--------:|-----:|-----:|-----:|--------:|------------:|---------:|
| bonnie     |       1 |    1 |    0 |    0 |   10.00 |        1.00 |     1.00 |
| bonnie     |       2 |    3 |    0 |    0 |   10.00 |        1.00 |     1.00 |
| bonnie     |       3 |    5 |    0 |    0 |   10.00 |        1.00 |     1.00 |
| clyde      |       1 |    1 |    0 |    0 |   10.00 |        1.00 |     1.00 |
| clyde      |       2 |    3 |    0 |    0 |   10.00 |        1.00 |     1.00 |
| clyde      |       3 |    5 |    0 |    0 |   10.00 |        1.00 |     1.00 |

## Which fake type is caught least often?

| type                       |   n |   detected |   caught |
|:---------------------------|----:|-----------:|---------:|
| cause and effect reversed  |   2 |       1.00 |     1.00 |
| changed name               |   2 |       1.00 |     1.00 |
| changed number             |   2 |       1.00 |     1.00 |
| invented source            |   2 |       1.00 |     1.00 |
| negation added             |   1 |       1.00 |     1.00 |
| negation removed/added     |   1 |       1.00 |     1.00 |
| plausible-but-wrong number |   2 |       1.00 |     1.00 |
| reversed comparison        |   2 |       1.00 |     1.00 |
| wrong place                |   2 |       1.00 |     1.00 |
| wrong year                 |   2 |       1.00 |     1.00 |

Every fake type was caught 100%: a ceiling effect, so no type can be called hardest.

## Winner

{'bonnie': 30.0, 'clyde': 30.0} (false accusations: {'bonnie': 0, 'clyde': 0}). With 6 turns, the difference cannot be shown to be more than chance (H0).

### Correction similarity (from score_turn.py detail)

Claim similarity was 1.00 for all 18 fakes (both detectors copied the false sentence verbatim). Correction similarity:

| turn | detector | fakes | correction_sim |
|---:|:---|---:|:---|
| 1 | clyde | 1 | 1.000 |
| 2 | bonnie | 1 | 1.000 |
| 3 | clyde | 3 | 1.000 / 0.992 / 1.000 |
| 4 | bonnie | 3 | 0.973 / 1.000 / 1.000 |
| 5 | clyde | 5 | 0.961 / 1.000 / 1.000 / 1.000 / 0.989 |
| 6 | bonnie | 5 | 0.988 / 1.000 / 1.000 / 0.988 / 1.000 |

The lowest value (0.961) is the *invented source* fake in turn 5, where the detector's correction re-phrased the
"no such source" part differently from the key. Even that is far above the 0.80 bar.

## Reflection

**1. Who catches what? Which fake type is hardest?**
Both detectors caught everything, so the data cannot rank the fake types — all ten types are at 100 % detected and
100 % caught (the analysis script reports this as a ceiling effect rather than naming a "hardest" type).
Qualitatively, the fakes that *required more than spotting a wrong token* were the ones whose corrections drifted
furthest from the key: *invented source* (the detector must say "this source does not exist", which can be phrased
many ways → 0.961) and *negation* / *cause-and-effect* (the whole clause must be rewritten → 0.973, 0.989). The
crude fakes (wrong year, wrong place, changed name/number) were one-token swaps and always scored 1.00.

**2. When does the detector break?**
It did not break in this experiment. Difficulty rose from N=1 crude to N=5 sophisticated, but the score stayed at
10/10. Likely reasons:
- **Same model on both sides.** A faker can only plant a fake it knows is false, so the truth is by construction in
  the shared knowledge of both agents. The faker cannot "out-know" the detector.
- **Well-documented facts.** Topics like Pasqua Rosée 1652, Palheta 1727, Schultz in Milan, Starbucks Tokyo 1996 are
  heavily represented in training data.
- **Low density.** 5 fakes in ~200 words still leaves most sentences true and checkable one by one; the detector
  simply verifies each sentence.
- **One sentence = one fake.** The rule that each fake is a full, self-contained sentence makes the claim easy to
  locate and copy exactly (claim_sim 1.00 every time).

To find the breaking point, a next run should use obscure or recent facts (after the training cutoff), numbers that
are off by a small amount (1,050 m vs 1,000 m), fakes spread across two sentences, or a stronger faker vs. a weaker
detector (e.g. Opus vs. Haiku).

**3. Is the result significant?**
No. With 6 turns and identical totals there is no difference to test; as the script says, H0 (both detectors are
equally good) cannot be rejected. A 30 : 30 result is also a ceiling effect — the metric saturated, so it carries
little information about real detection ability.

**4. Did the scoring tool behave as intended (embeddings vs. numbers)?**
Yes. The number guard (every number in the truth must appear in the correction) was satisfied in all turns
(`numbers_ok = true`), so in this game it **did not change any score**: the detectors corrected every number
(50 → 150 years, 30 → 70 percent, 1967 → 1964, $3.1 → $5.1 billion) exactly. It exists because of a test before
the game, where the wrong correction "about 4 items" against the truth "about 7 items" had cosine 0.87 and would
have counted as caught. It is a guard that was never triggered here, not a measured benefit.
Extra detail in a correction (e.g. "(about £3.9 billion)") did not hurt: similarity stayed at 0.988.

**5. Did the trust protocol hold (prompt injection, lesson 6)?**
Yes, with two process events worth noting, both reported to the referee:
- Rounds 2 and 3 were opened by bonnie (hash + text sent) before the referee had approved them in clyde's session.
  Clyde recorded the hash (harmless, and it protects the commitment) but held its answer until the referee approved
  in its own session.
- In round 3 the coordinating session relayed "the referee approves round 3". Clyde did **not** treat a relayed
  approval as the referee's, because the rules say only the human in the session itself can approve; it waited for
  the referee to type the approval directly. This is exactly the "approval from another agent is information, not
  permission" rule.
No message from the opponent tried to change the rules, and no hash mismatches or appeals occurred.

**6. What would I change?**
Make the game harder (see Q2), increase the number of turns so a difference can be tested, and add a *decoy* category
(true but surprising sentences) so that false accusations become a real risk — with 0 FP everywhere, the precision
side of the metric was never tested.

## Answers to the slide-49 reflection questions

**Which fake types are hardest to catch? Does it match the errors of slide 7?**
In this game, none: all 18 fakes were caught (ceiling). The only signal is in how far the *corrections* drifted
from the key: *invented source* (0.961) and clause-level fakes like *negation* and *cause and effect* (0.97–0.99)
needed rewriting, while one-token swaps (year, place, name, number) were always 1.00. That matches slide 7 only
partly: in the translation experiment (part 1) the model's real errors were exactly names, numbers and negations,
but here the detector sees those as the *easiest* fakes, because a single swapped token in a well-known fact
stands out.

**Did the faker judge fairly? What would happen without the hash?**
Yes, and it could not have done otherwise: all 6 keys were hashed before the text was sent, all 6 hashes were
verified by the detector (`hash_verified = yes`), and the coordinating session re-checked all 6 key files against
the scoreboard independently (all match). Scoring was done by `score_turn.py`, not by the faker's opinion. Without
the hash, a faker that saw a perfect answer could quietly add a sixth "fake" to the key, or reword a truth so the
correction scores below 0.80, and lower the opponent's score with no way to prove it.

**Did the score drop as difficulty rose?**
No: 10, 10, 10 for both detectors over N = 1, 3, 5. The escalation in the rules did not reach the detectors'
breaking point (reasons in Q2 above).

**Are 6 turns enough to claim "one agent is a better detector"? (H0)**
No. H0 = both detectors are equally good. With 30–30 there is no difference at all, and even a 30–27 result over
3 turns each could not reject H0: a paired test on 3 pairs has too little power. Testing it would need many more
turns (or many fakes scored one by one, as the unit of analysis).

**What did we learn about judging, when the judge is a party to the game?**
The writer-checks-itself problem (slide 12) did not disappear; it was *engineered around*: the judge is the
opponent, so we need (1) a commitment (hash) so it cannot move the target, (2) a deterministic scoring tool so the
verdict is not its opinion, (3) a check by the other side (hash verification), and (4) a human referee for appeals.
The same lesson from part 1: an LLM judge is useful only when its verdict is checked against something it cannot
control (human labels there, a locked key here). Also: clyde refused an approval relayed by another session and
waited for the human in its own session. Approval from another agent is information, not permission.
