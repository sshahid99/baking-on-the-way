# Review 2026-11-17 — VERDICT: FAIL

- verify_plan.py: FAIL. H9: Knox Kettle (O1117-05, C07) is in the cleaned orders but is neither routed nor declined. Recomputed profit $278.84 (plan $278.83); 246/246 pieces fresh.
- Hand check, C09 Cedar Springs Cafe (oldest tray at delivery: tray 8, ends 377): C12 leaves 381.0 + 7.206 leg = arrives 388.2 (6:28). Wanted by 390, so it is on time. Tray age 388.2 - 377 = 11.2 min (<15), full share 1.0. Revenue 30 x $2.70 x 1.0 = $81.00, which matches the order's revenue_full of 81.0. Difference $0.
- Whole-plan revenue: all orders except C07 at list price is $689.40. The late stops C02 (+11.1 min), C01 (+12.9) and C11 (+9.9) get 0.8 share, so -$17.10, -$19.80 and -$15.90. $689.40 - $52.80 = $636.60, which matches the claim.
- Cleaning: 13 raw rows become 9 orders. Nothing was declined and no flags were raised. Prices match raw and all submissions were before the 9 PM cutoff. Notes are harmless text.
- Routing: C07 (Knox Kettle, 30 pieces, $82.50) is not on the route, and declined_by_planner is `{}`. The planner's own log says "decline C07" (round 1, +$18.02), yet no reason was written. Rosa would never be told. The old-rule plan did route C07.
- Rosa wording: no customer is both declined and routed, so this check does not apply. The missing decline is itself the problem.
- Sanity: $278.83 vs old rule $38.88 is more than 3x and more than $150 above it. The reason I can name is that the old rule declined C02, zig-zagged the stops, and delivered a stale first half (see B3). It is explainable but still large.
- Planned late stops: C01, C11 and C02 (9.9–12.9 min late, 20% off) should be listed in "Needs your eye" (S13).
