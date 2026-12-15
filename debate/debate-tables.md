# Catch the fake · tables (generated)

![debate](debate.png)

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
