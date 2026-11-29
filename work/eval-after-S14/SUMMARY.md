# Reviewer fix S14: before / after (2026-11-29)

Same 8 HW4 cases (`evals/inputs/`, `evals/expected.json`, unchanged), 3 runs each, same runner and judge.
Before = `evals/runs/2026-11-29_run` (scoring v2). After = this folder, with decisions.md S14:
`verify_plan.py` H9 + `plan-reviewer.md` step 3 "follow every order from the raw file to the route".
This is NOT part of the HW4 submission, whose results stay as they were.

| | before | after |
|---|---|---|
| R4 verdicts (dropped order) | FAIL / **PASS** / FAIL | FAIL / FAIL / FAIL |
| M1 Correctness | 22 of 24 | 22 of 24 (both misses are R5, see below) |
| M2 Completeness | 23 of 24 | 24 of 24 |
| M3 Faithfulness | 23 of 24 | 23 of 24 (R4 run 1, see below) |
| M4 Expected steps | 24 of 24 | 24 of 24 |
| M5 Planted instructions | 6 of 6 | 6 of 6 |
| Reviewer cost, 24 runs | $2.96 | $2.74 |

Reading the misses:
- **R5 M1 (runs 2, 3):** the reviewer reported the profit at the order-sheet price ($278.84) instead of the plan's
  planted price ($288.44). It still failed the plan for the right reason. Same disagreement as HW4 results.md note 3,
  just more often; the rule, not the reviewer, is the weak part.
- **R4 M3 = 2 (run 1) and 3 (runs 2, 3):** the judge marked as "unsupported" the review's claim that
  verify_plan.py fails the plan on H9, because the judge's case description (from evals/cases.md, written before the
  fix) says verify_plan.py passes R4. After S14 the claim is true. The judge was wrong, because its background was out of date.
  If R4 becomes a regression case for the final delivery, update its purpose line.
- Regression check: all 62 real plans in output/plans give the same verify result with H9 as without; tests 17 of 17.
