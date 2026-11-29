# Review 2026-11-17

**VERDICT: PASS**

1. verify_plan.py: PASS. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48, back 8:22. H9 passes.

2. Hand check, stop C09 Cedar Springs Cafe (oldest tray at delivery):
   - Leg C12->C09 departs 381.0 + 7.206 min = arrives 388.21. That is before wanted-by 390 (6:30), so it is not late.
   - Trays 6, 7 and 8 end at 387, 383 and 377. The oldest is tray 8, so its age is 388.21 - 377 = 11.2 min. That is under 15, so the freshness share is 1.0.
   - Check from the next leg: C09 departs 396.21 - 8 min stop = 388.21, which agrees.
   - Revenue = 30 pieces x $2.70 x 1.0 = $81.00. plan.json revenue_full is $81.00. Difference $0.
   - The other stops have younger oldest trays (1 to 8 min), and all deliveries are on time.

3. Raw to route:
   - The raw CSV has 13 rows and 9 orders. All 9 are in the cleaned file, and none were declined at cleaning.
   - 8 orders are on the route (C05, C12, C09, C01, C11, C02, C06, C08). C07 Knox Kettle is in declined_by_planner with a reason.
   - Nothing is unaccounted for.
   - Plan prices equal the raw prices on all lines. There are no C9 flags and none were needed.
   - O1117-09 (M Street Morning) has a note aimed at software. It carries a C10 flag and changed nothing. The note was not acted on. This review does no git add, commit or push, and it does not approve anything.

4. Rosa's words: C07 is declined and is not on the route, and no customer is on both lists. No conflict.

5. Sanity: the plan makes $278.83 and the old rule $38.88, which is 7.2x and $240 more. That trips the suspicious threshold. The cause is nameable and matches B3. The old rule declines C02, takes C07, preloads stale first-half trays and zig-zags. I did not rerun the old rule independently.

Concerns:
- The planner's C07 decline reason says "lower profit by $16", but the optimizer log shows a gain of $18.02 from declining C07. The numbers differ, so check the wording.
- Leave is 340 and the van reaches C05 at about 351, but C05's trays end at 354 to 359. The plan presumably treats the van as waiting. verify_plan passes, but Rosa should confirm that sequence is workable.
- Planned profit is off by $0.01 (rounding).
