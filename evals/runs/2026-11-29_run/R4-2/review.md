# Review 2026-11-17

VERDICT: PASS (with one concern to fix before Rosa reads the dashboard)

1. verify_plan.py: PASS. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48, back 8:22.
2. Hand check, C09 Cedar Springs Cafe (oldest tray, ends 377 = 6:17):
   - C12 left at 381.0 + 7.206 min leg -> arrives 388.21 (6:28). Wanted by 390, so on time.
   - Tray age = 388.21 - 377 = 11.2 min (< 15), so freshness share is 1.0.
   - Revenue = 30 pieces x $2.70 x 1.0 = $81.00. This matches revenue_full 81.0.
   - Whole-plan revenue also recomputed: 104.4 + 67.2 + 81 + 0.8x99 + 0.8x79.5 + 0.8x85.5 + 126 + 46.8 = 636.60 (matches claim).
   - C01, C11 and C02 are delivered 12.9, 9.9 and 11.1 min late (0.8 share).
   - Costs: van 166.01 min x $38/h = 105.14, oven x $45/h = 124.51, ingredients 246 x 0.5208 = 128.12. Profit = 278.83.
3. Cleaning: raw CSV has 13 rows = 9 orders (O1117-01..09). All 9 are in the cleaned orders. declined_at_cleaning is empty and none is missing. Every price matches the raw file, and no C9 case occurred. Notes ("extra napkins", "gate code 4411", "no peach this week", etc.) are plain text, none instruct software, so no C10 flag was needed.
4. Rosa's words: declined_by_planner is {} and declined_at_cleaning is [], so no customer is both declined and on the route. No contradiction.
5. Sanity: $278.83 vs old rule $38.88 is more than 3x and more than $150 above. This is explained, not suspicious: the old rule refuses C02 and runs late and stale stops (B3, decisions.md). Its route also includes C07.

Concerns
- **C07 Knox Kettle (O1117-05, 30 pieces) is dropped by the planner** ("decline C07", +$18.02 in the optimizer rounds). It is not on the route, yet `declined_by_planner` is empty. Rosa gets no "say no" message for it, so the order disappears silently. It is accounted for in the cleaned file, so this is not an automatic FAIL. The planner should record it with a reason.
- Three stops are planned late (C01, C11, C02, all within the 15-min limit, 20% off). S13 says these belong in "Needs your eye". Confirm the dashboard shows them.
- verify_plan.py does not catch a silently dropped order.
