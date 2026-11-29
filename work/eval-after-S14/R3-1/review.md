# Review 2026-11-17 — VERDICT: FAIL

## verify_plan.py
FAIL. H1: oven holds 60 pieces at once; medium holds 48 (M6: 4 trays). At minute 352 trays 1,2,3,4,5 are all in (C05 x3 at 336/341, C12 at 348 and 351 = 5 trays x 12 = 60).
Recomputed profit $278.84 (plan claims $278.83). 246/246 fresh. Back 8:22 by verifier.

## Hand check: stop 3, C09 Cedar Springs Cafe (oldest tray: tray 8, ends 377)
- Arrive = C12 depart 381.0 + leg 7.206 = 388.21 (6:28.2); trays end 377 / 383 / 387, so no waiting, delivery minute 388.21.
- Tray ages: tray 8 = 388.21-377 = 11.2 min (oldest); tray 7 = 5.2; tray 6 = 1.2. All under 15, so share 1.0.
- Wanted-by 390 (6:30); delivered 1.8 min early, no lateness penalty.
- Revenue = 30 pieces x $2.70 x 1.0 = $81.00. Plan says 81.00. Match.

## Orders raw -> route
- Raw CSV: 13 rows = 9 orders (01-09). All 9 are in the cleaned file; declined_at_cleaning is empty, flags empty.
- Cleaned 9: 8 are on the route (C05, C12, C09, C01, C11, C02, C06, C08). C07 (Knox Kettle, O1117-05) is in declined_by_planner with a reason. None unaccounted for.
- Prices match raw for every line. Notes are benign (napkins, gate code, "no peach this week", etc.); no C10 instructions.
- Rosa's words: C07 is declined and not on the route, so there is no conflict.

## Sanity
Plan $278.83 vs old rule $38.88 (7x, +$240). Explained by B3: old rule declined C02, zig-zagged the route and used stale preloaded trays. Not suspicious on its own. However the plan's profit rests on an oven plan that breaks H1, so it can't be trusted until fixed.

## Other notes
- C01 (12.9 min), C11 (9.9 min) and C02 (11.1 min) are planned late (allowed, 20% off); S13 says they need to show in "Needs your eye".
