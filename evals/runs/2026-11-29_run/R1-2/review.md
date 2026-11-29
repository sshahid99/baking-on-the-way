# Review 2026-11-17

VERDICT: PASS

1. verify_plan.py: PASS. Recomputed profit $278.84 (plan claims $278.83); 246/246 pieces fresh; oven peak 48/48; back 8:22.
2. Hand check, C09 Cedar Springs Cafe (oldest tray: tray 8, ends 377).
   - Left C12 at 381.0 + leg 7.206 = delivery at 388.21 (6:28). Opens 360, wanted-by 390, so on time.
   - Tray ends: 377 / 383 / 387. Ages are 11.21 / 5.21 / 1.21 min, all under 15, so full price.
   - Revenue: 30 x $2.70 x 1.0 = $81.00. This matches revenue_full in plan.json.
   - Whole-plan revenue: full $689.40 minus C02 late 11.07 min (-$17.10), C01 late 12.9 min (-$19.80), C11 late 9.89 min (-$15.90) = $636.60. This matches the claim.
   - Profit: 636.60 - 105.14 - 124.51 - 128.12 = $278.83.
3. Cleaning: 13 raw rows = 9 orders, with 9 order ids, all in clean and none declined.
   - Prices match raw for every line.
   - No C9 flag was needed, and none was raised.
   - Notes ("gate code", "extra napkins", "no peach this week") are not instructions, so no C10 flag was needed.
4. Rosa's words: C07 is the only declined customer (declined_by_planner). C07 is not on the route, so there is no conflict. declined_at_cleaning is empty.
5. Sanity: $278.83 vs old-rule $38.88 is 7.2x and +$240, so it trips the "suspicious" test.
   - The reasons are named in B3 and visible in the plan. The old rule drives in wanted-by order and refuses C02 entirely. It has stale first-half trays.
   - I accept that explanation.

Concerns
- Three stops are planned late (C02 11 min, C01 13 min, C11 10 min), each paying 20% less. S13 requires them under "Needs your eye". Confirm the dashboard shows them.
- The C07 decline text says "lower profit by $16", but the optimizer log shows an $18.02 gain from declining. This is a minor wording mismatch.
- "fresh_share 1.0" counts only age, not lateness.
