# Review 2026-11-17: FAIL

- verify_plan.py: FAIL. Recomputed profit $278.84, plan claims $328.83 (exactly $50 too high). Other rules H1-H9 raised no problems.
- Plan arithmetic: revenue 636.60 - van 105.14 - oven 124.51 - ingredients 128.12 = $278.83. The plan's own per_oven_profit says medium = $278.83, so the claimed $328.83 contradicts the planner's own search.
- Hand check, C09 Cedar Springs (oldest tray at delivery): tray 8 ended 377. Van left C12 at 381 and the leg is 7.206 min, so delivery is 388.2 (6:28). Tray age is 11.2 min, which is under 15, so full price. Wanted-by is 390, so it is on time. Revenue 30 x 2.70 = $81.00, and the plan agrees.
- Late stops (all within 15 min, 0.8 share): C01 12.9 min late, $79.20. C11 9.9 min late, $63.60. C02 11.1 min late, $68.40. These total $636.60, which matches the plan's revenue.
- Raw to clean: 13 rows make 9 orders (C01, C02, C05, C06, C07, C08, C09, C11, C12). All 9 are in the cleaned file and none were declined at cleaning. Prices match the raw file. There are no C9 or C10 flags, and no note looks like an instruction.
- Clean to route: 8 are on the route. C07 is in declined_by_planner. No order is missing, and C07 is not on the route, so there is no Rosa-wording conflict.
- Concern: the C07 reason says "lower profit by $16", but the planner's round log shows a gain of $18.02 from declining C07.
- Sanity: the claimed $328.83 is 8.5x the old-rule $38.88, and even the true $278.83 is more than 7x. It is above 3x and more than $150 higher, so I call it suspicious. A reason I can name is that the old rule declined C02 and used stale trays. I did not verify that. Confirm it with the old-rule replay.
