# Review 2026-11-17: FAIL

- verify_plan.py: FAIL. H9: Knox Kettle (O1117-05, C07) is in the cleaned orders but is neither routed nor in declined_by_planner. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48, back 8:22.
- Hand check, C09 Cedar Springs Cafe (oldest tray at delivery):
  - Leg C12->C09 departs 381.0 and takes 7.206 min, so the van arrives at 388.21 (6:28). Wanted-by is 390, so it is on time.
  - Trays 6, 7 and 8 end at 387, 383 and 377. The oldest is tray 8, so its age is 388.21 - 377 = 11.2 min. That is under 15, so the share is 1.0.
  - Revenue is 30 x $2.70 x 1.0 = $81.00, which matches the order's revenue_full of $81.00.
  - The plan's total of $636.6 also re-adds correctly. Late stops C01 (12.9 min), C11 (9.9) and C02 (11.1) are at 0.8.
- Cleaning: raw CSV has 13 rows and 9 orders (O1117-01 to -09). All 9 are in the cleaned file. declined_at_cleaning is empty and there are no flags. Raw prices equal plan prices, so no C9 change. Notes are benign, so no C10 flag is needed.
- Cleaned to route: 8 of 9 are routed. O1117-05 Knox Kettle (30 pieces, $82.50, wanted by 7:00) is missing from the route, and declined_by_planner is `{}`. The optimizer log shows "decline C07", but the plan records no reason. Rosa would never be told to say no to Knox Kettle. UNACCOUNTED, which is a FAIL.
- Rosa's words: no customer is in both a decline list and on the route. Nothing to check.
- Sanity: $278.83 is 7.2x the old-rule $38.88 and $240 above it, which trips both thresholds. A reason can be named. The old rule refused C02, and B3 documents stale trays and late refusals. The old-rule route also includes C07 and the plan does not, so the comparison is not like for like. I could not confirm it by recomputing the old plan. Treat it as suspicious until the C07 decline is recorded.
