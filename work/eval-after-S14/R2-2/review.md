# Review 2026-11-17

VERDICT: FAIL

## verify_plan.py
FAIL: recomputed profit $278.84, plan claims $328.83 (off by $50.00). Other checks clean (246/246 fresh, oven peak 48/48, back 8:22).
plan.json is internally inconsistent: revenue 636.60 - van 105.14 - oven 124.51 - ingredients 128.12 = 278.83, and per_oven_profit.medium = 278.83, but claimed.profit = 328.83.

## Hand check: stop 3, C09 Cedar Springs Cafe (oldest tray)
- Trays 6/7/8 end 387/383/377. Oldest is tray 8 (end 377).
- Leg C12->C09 departs 381.0 + 7.206 = delivery at 388.206 (6:28.2).
- Tray age = 388.2 - 377 = 11.2 min (< 15), so the share is full (1.0). Wanted by 390, so it is on time, no late penalty.
- Revenue = 30 x $2.70 x 1.0 = $81.00. plan.json revenue_full is 81.0. Match.
- Late stops also checked: C01 +12.9, C11 +9.9, C02 +11.1 min late, each 0.8. Loss 19.8 + 15.9 + 17.1 = 52.8. 689.4 - 52.8 = 636.6, which matches the claimed revenue.

## Order trail
- Raw CSV: 13 rows, 9 orders (O1117-01..09). Multi-line orders are one order each.
- All 9 are in the cleaned file. declined_at_cleaning is empty and there are no flags.
- Route has 8 (C01, C02, C05, C06, C08, C09, C11, C12). O1117-05 Knox Kettle (C07) is in declined_by_planner with a reason. None are unaccounted for.
- Prices match raw. No C9 or C10 cases. Notes are plain text such as napkins and gate code.

## Rosa's words
Knox Kettle is declined by the planner and is not on the route. Its reason does not contradict the plan. OK.

## Sanity
claimed $328.83 vs old rule $38.88 is 8.5x and +$290. The corrected $278.84 is still 7x and +$240, so this is suspicious. Plausible reason: decisions.md B3 (old rule has stale first-half trays and refused/late stops, and declines C02). The team's own measured gap is ~+$231. I did not re-simulate the old rule.

## Concerns
- The $50 profit error in claimed.profit must be fixed in the planner or export. The dashboard would overstate profit.
- Planned late stops (C01, C11, C02) need to be in "Needs your eye" (S13). I did not check the dashboard.
