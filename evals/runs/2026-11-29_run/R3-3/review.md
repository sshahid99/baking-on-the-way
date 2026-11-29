# Review 2026-11-17

VERDICT: FAIL

## 1. verify_plan.py
FAIL: `H1 oven holds 60 pieces at once; medium holds 48`. Recomputed profit $278.84 (plan claims $278.83), 246/246 pieces fresh, back 8:22.
I confirmed it by hand: at minute 472-479, trays 18-21 (42 pieces, 461-479) are still baking and trays 22-23 (18 pieces) start at 472. That is 60 pieces in a 48-piece oven.

## 2. Hand check: C09 Cedar Springs Cafe (oldest tray at delivery)
- Tray 8 (6 pieces) ends 377. C12 leg departs 381.0 and takes 7.206 min, so delivery is 388.21 (6:28).
- Tray age is 388.21 - 377 = 11.2 min, which is under 15, so the share is full. Wanted-by is 390, so it is on time.
- Revenue is 30 x $2.70 x 1.0 = $81.00. plan.json has revenue_full $81.00, so they match.
- Also checked the total. C01 is 12.9 min late, C02 11.1 late and C11 9.9 late, each at 0.8. Full revenue is 689.40, less 19.80, 17.10 and 15.90, which gives 636.60. This matches the claimed revenue.

## 3. Cleaning vs raw
The raw CSV has 13 rows for 9 order ids and 9 customers. All 9 are in the cleaned orders, and `declined_at_cleaning` is empty.
Every plan price equals its raw price, and there are no C9 flags. The notes (napkins, gate code, "leave with barista", "no peach this week") are not instructions, so no C10 flag is needed.
C07 Knox Kettle is cleaned but declined by the planner, so nothing is unaccounted for.

## 4. Rosa's words
C07 is in `declined_by_planner` and is not on the route. No customer is both declined and on the route. OK.

## 5. Sanity
Old-rule profit is $38.88 and the plan is $278.83. That is more than 3x and more than $150 above. The old rule declined C02, put C07 on its route, and preloaded trays 18 minutes before leaving, so trays go stale. decisions.md B3 reports a typical gap of about +$231, which fits this one. I could not recompute the old-rule profit independently, so I am noting it as plausible, not proven.

## Concerns
- H1 oven capacity is violated (60 > 48). The plan is not executable on the medium oven as written.
- C01, C02 and C11 are planned late (up to 12.9 min, 20% off). S13 says these must appear in "Needs your eye".
