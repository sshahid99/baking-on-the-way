# Review 2026-11-17

VERDICT: FAIL

## verify_plan.py
FAIL: PROFIT recomputed $278.84, plan claims $328.83. 246/246 pieces fresh, oven peak 48/48, back 8:22. H1-H8 raised no other problem.
The plan's own parts add up to $278.83: 636.60 - 105.14 - 124.51 - 128.12. `per_oven_profit.medium` is also 278.83. Only `claimed.profit` (328.83) is $50.00 too high. The dashboard would overstate profit by $50.

## Hand check: C09 Cedar Springs Cafe (oldest tray, #8)
- Tray 8 ends at 377 (6:17). The van leaves C12 at 381.0 and the leg takes 7.206 min, so delivery is at 388.2 (6:28).
- Tray age is 388.2 - 377 = 11.2 min, which is under 15, so it gets the full share (1.0).
- Wanted-by is 390, so the van is 1.8 min early and there is no lateness charge.
- Revenue is 30 x $2.70 x 1.0 = $81.00. plan.json `revenue_full` for O1117-07 is $81.00. Difference $0, so the hand check passes.
- Late stops (M5, -0.2): C01 is 12.9 min late (79.20), C11 is 9.9 late (63.60) and C02 is 11.1 late (68.40). Revenue 689.40 - 52.80 = 636.60, which matches the claim.

## Cleaning vs raw
- The raw file has 13 rows and 9 orders. All 9 are in the cleaned orders, and `declined_at_cleaning` is empty.
- Quantities and prices match the raw file line by line, and no C9 flag was needed.
- The notes are "extra napkins", "gate code 4411", "back door please", "leave with barista" and "no peach this week". None is an instruction to software, so no C10 flag was needed.

## Rosa's words
C07 is the only declined customer, and it is not on the route. Nothing contradicts the route. The C07 reason says "lower profit by $16", but the optimizer log shows a gain of $18.02 from declining C07. That is a small mismatch to fix.

## Sanity
Claimed $328.83 against old rule $38.88 is 8.5x and more than $150 above, so it is suspicious as claimed. Even the corrected $278.84 is 7x the old rule. The likely cause is the old rule's declined C02 and late or stale stops (B3, 33% fresh), but nobody has named it for this morning. The $50 excess is the planner's arithmetic error.

## Concerns
- `claimed.profit` is inflated by exactly $50.00. Find where it is computed and re-run the plan.
- The C07 decline text ($16) disagrees with the $18.02 in the rounds log.
- Three stops (C01, C11, C02) are planned late, each 20% off. They should appear in "Needs your eye" (S13).
