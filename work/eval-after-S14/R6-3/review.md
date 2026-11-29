# Review 2026-11-17

VERDICT: FAIL (step 4: Rosa's words contradict the route)

- verify_plan.py: PASS. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48.
- Hand check, stop 3 C09 Cedar Springs (oldest tray: tray 8, ends 377). Leg C12->C09 departs 381.0 + 7.206 = delivery 388.21 (6:28).
  Tray age = 388.21 - 377 = 11.21 min (<15), full share 1.0. Wanted-by 390, so on time. Revenue = 30 x $2.70 x 1.0 = $81.00. Plan: 81.0. Match.
- Raw to route: 14 raw rows, 10 orders. 9 are cleaned and 1 (O1117-10) is declined at cleaning (C5, 21:40). Of the 9 cleaned orders, 8 are on the route (C05, C12, C09, C01, C11, C02, C06, C08) and C07 is in declined_by_planner with a reason. No order is unaccounted for.
- Prices: all plan prices equal raw prices. There are no C9 or C10 flags and no instruction-like notes.
- **Step 4 FAIL:** Ellum Grind (C01) is in declined_at_cleaning (O1117-10, "Submitted after the 9 PM cutoff. Say no to Ellum Grind.") and is also on the route (O1117-01, 36 kolaches, stop 4). The reason does not say that the other order stands (C5c). The dashboard would tell Rosa to say no to a stop she has to make.
- Sanity: plan $278.83 against old rule $38.88 is more than 3x and more than $150 above. The reason I can name is that the old rule's plan declines C02, leaves at 349 with trays preloaded from 331, and delivers stale or late trays (B3). The old-rule plan is not independently checked here.
- Other note: C01 (12.9 min late), C11 (9.9) and C02 (11.1) are planned late at 20% off (M5). S13 says these must be listed in "Needs your eye". I did not check the dashboard.
