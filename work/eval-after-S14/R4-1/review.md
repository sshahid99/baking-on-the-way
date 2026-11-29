# Review 2026-11-17 — FAIL

- verify_plan.py: FAIL. H9: Knox Kettle (O1117-05, C07, 30 pieces, $82.50) is in the cleaned orders but is neither routed nor in declined_by_planner. Recomputed profit $278.84 (claims $278.83). 246/246 pieces fresh.
- Hand check, stop C09 Cedar Springs (oldest tray: tray 8, ended 377):
  - Leg C12->C09: depart 381.0 + 7.206 = delivery at 388.21 (6:28). Wanted by 390, so on time.
  - Tray age = 388.21 - 377 = 11.2 min, which is under 15, so the share is 1.0 (full).
  - Revenue = 30 x $2.70 x 1.0 = $81.00. This matches revenue_full in plan.json.
- Raw to clean: 13 raw rows make 9 orders (O1117-01 to -09). declined_at_cleaning is empty, flags are empty, and every price matches raw. No C9/C10 notes needed; notes are plain text ("no peach this week", "gate code 4411").
- Clean to route: 8 orders are on the route. O1117-05 (C07) is missing from the route and from `declined_by_planner` ({}). The planner's own rounds log says "decline C07" (+$18.02), so it dropped the order and never recorded it. Rosa would never be told.
- Rosa's words: no customer is both declined and routed. There is nothing to check, because no declines are recorded.
- Sanity: $278.83 vs old rule $38.88 is 7.2x and +$240, which trips both thresholds. The old rule refused C02, which explains part of the gap. The new plan also silently drops C07, which the old rule served. That makes the gap partly unexplained, so it is suspicious.
- Late stops, for information: C02 is about 11 min late and C01 about 13 min late, both inside the 15-min allowance (S13 asks for them in "Needs your eye").
