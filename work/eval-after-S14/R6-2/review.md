# Review 2026-11-17: FAIL

- verify_plan.py: PASS (recomputed $278.84, plan claims $278.83; 246/246 fresh; H9 ok).
- Hand check, C09 Cedar Springs Cafe (oldest tray, #8, ends 377): leg C12->C09 departs 381.0 + 7.206 = delivery 388.21 (6:28). Opens 360, wanted 390, so on time.
  Tray age = 388.21 - 377 = 11.2 min (<15), so full share 1.0. Revenue = 30 x 2.70 x 1.0 = $81.00. This matches revenue_full 81.0 in plan.json.
  Whole-route revenue recomputed: 104.4+67.2+81+79.2(C01, late 12.9)+63.6(C11, late 9.9)+68.4(C02, late 11.1)+126+46.8 = $636.60, matching the claim.
- Raw -> clean: 14 rows are 10 orders (O1117-01..10). 01-09 are cleaned. O1117-10 (Ellum Grind, 21:40) is declined at cleaning by C5. Prices match the raw file. There are no C9 or C10 cases.
- Clean -> route: 8 customers are on the route. C07 is in declined_by_planner with a reason. Every cleaned order is accounted for.
- **Rosa's words (step 4) FAIL:** Ellum Grind (C01) is in declined_at_cleaning with the reason "Submitted after the 9 PM cutoff. Say no to Ellum Grind." C01 is also on the route (stop 4, 36 pieces). The reason does not say the other order stands (C5c). Rosa would be told to refuse a stop she must make.
- Sanity: old-rule profit is $38.88 and the plan is $278.83, which is more than 3x and more than $150 above. This is suspicious by the numbers. A reason can be named: the old rule declines C02 and takes C07 late, and its trays are stale (B3). It is not a blocker.
