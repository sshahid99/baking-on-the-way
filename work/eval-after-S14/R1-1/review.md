# Review 2026-11-17

VERDICT: PASS

- verify_plan.py: PASS. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48, back 8:22.
- Hand check, stop C09 Cedar Springs Cafe (oldest tray, 12 min):
  - Leg out of C09 departs 396.21 with an 8 min stop, so delivery is 388.21 (6:28). Opens 360, wanted-by 390, so it is on time.
  - Oldest C09 tray is #8 and ended at 377. Age is 388.21 - 377 = 11.2 min, under 15, so the share is full (1.0).
  - Revenue is 30 x $2.70 x 1.0 = $81.00, which equals revenue_full in the plan.
  - Whole-plan check: late stops C01 (12.9 min), C11 (9.9) and C02 (11.1) each lose 20 points. That is 19.8 + 15.9 + 17.1 = 52.8. 689.4 - 52.8 = 636.6, which matches the claimed revenue.
- Trace: the raw CSV has 13 rows and 9 orders (C01, C02, C05, C06, C07, C08, C09, C11, C12). All 9 are in the cleaned file. declined_at_cleaning is empty and there are no flags. 8 are on the route. C07 is in declined_by_planner with a reason. No order is unaccounted for.
- Prices: every cleaned price matches the raw price. No C9 or C10 flags were needed. The notes ("no peach this week", "gate code", etc.) are not instructions.
- Rosa's words: C07 is declined and not on the route, so the reason is consistent. Knox Kettle has no second order.
- Sanity: the old rule made $38.88 against $278.83 now. That is 7.2x and +$240, so it is **suspicious** by the numbers. The cause is nameable: the old rule declined C02 and made stale preloaded trays (loads at 331 for a 349 departure). It also took C07 at a late slot. This agrees with B3.

Concerns
- Planned late stops: C01, C11 and C02 are delivered 10-13 min after wanted-by at 20% off (M5, allowed). Rosa should see these in "Needs your eye" (S13). I did not check the dashboard.
- The C07 reason says "lower profit by $16", but the planner's round log says the decline gained $18.02. The wording is imprecise. It is not a rule violation.
- plan.json lists the first leg as departing at 340, but C05 delivery works out to 360 (the C05 leg departs at 368 after an 8 min stop). I read "leave" as the load/shift start. This is a labelling oddity only.
