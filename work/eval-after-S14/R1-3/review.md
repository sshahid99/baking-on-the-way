# Review 2026-11-17

VERDICT: PASS

- verify_plan.py: PASS. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48, back 8:22.
- Hand check, C09 Cedar Springs Cafe (oldest tray at delivery: tray 8, out of the oven at 377):
  - Arrive = C12 depart 381.0 + leg 7.206 = 388.21 (6:28.2). Wanted-by is 390, so it is on time.
  - Tray age = 388.21 - 377 = 11.2 min, which is under 15, so the share is full (1.0).
  - Revenue = 30 x $2.70 x 1.0 = $81.00. Plan.json has the same order total (revenue_full 81.0).
  - Whole-plan cross-check: full price of the 8 routed orders is $689.40. C01 is 12.9 min late (x0.8, -$19.80), C11 is 9.9 late (-$15.90) and C02 is 11.1 late (-$17.10). That gives $636.60, which matches claimed revenue. Minus van 105.14, oven 124.51 and ingredients 128.12 gives $278.83.
- Raw to route: the raw CSV has 13 rows covering 9 order ids (O1117-01 to -09). All 9 are in the cleaned file. declined_at_cleaning is empty and so are the flags.
  - 8 are on the route: C05, C12, C09, C01, C11, C02, C06, C08.
  - 1 is in declined_by_planner: C07 (Knox Kettle, O1117-05), with a reason.
  - No order is unaccounted for.
- Prices: every price in the plan equals the raw price. There are no C9 flags and none are needed. The notes ("gate code", "no peach this week", etc.) are not instructions to software, so C10 does not apply.
- Rosa's words: C07 is declined only by the planner and is not on the route. No customer is both declined and routed, so there is no contradiction.
- Old rule: $38.88 vs plan $278.83, which is 7.2x and +$240. Nameable reasons: the old rule refuses C02, and its stale preloaded trays and its zig-zag wanted-by route lose money (B3). I did not re-simulate the old rule.

Concerns
- Three stops are planned late, 9 to 13 min, at 20% off: C01 Ellum Grind (12.9 min), C11 Cedars Roastery (9.9) and C02 Bishop Bean (11.1). S13 says they must be listed in "Needs your eye". I could not check the dashboard from plan.json, so someone should confirm it.
- The van waits about 32 min at C06 (arrives about 448, trays are ready at 479, delivery 480). That is allowed, but it costs van time.
