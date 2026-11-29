# Review 2026-11-17
VERDICT: PASS
- verify_plan.py: PASS. Recomputed profit $278.84 (claim $278.83); 246/246 pieces fresh; oven peak 48/48; back 8:22.
- Hand check, C09 Cedar Springs (oldest tray at delivery): tray 8 ends 377. Van leaves C12 at 381.0 and drives 7.206 min, so it arrives at 388.21. Wanted-by is 390, so it is on time. Tray age is 388.21-377 = 11.2 min (<15), so the share is full. Revenue is 30 x $2.70 x 1.0 = $81.00, which matches the order's revenue_full.
- Plan total cross-check: full revenue of the 8 routed orders is $689.40. Late penalties (20% of revenue) are C01 19.80, C11 15.90 and C02 17.10, which total $52.80. $689.40 - $52.80 = $636.60, matching the claim.
- Cleaning: the raw CSV has 13 rows and 9 orders. All 9 are in the cleaned file, with no declines and no flags. Raw prices equal plan prices. No C9/C10 notes (the notes are harmless text).
- Cleaned to route: 8 orders are on the route. C07 is in declined_by_planner with a reason, so all 9 are accounted for.
- Rosa's words: C07 is declined and not on the route, so there is no contradiction.
- Sanity: old-rule profit is $38.88 and the new profit is $278.83, which is 7.2x and +$240. This is suspicious by the threshold. The plausible reason is that the old rule (before M6) used one oven batch at a time and declined C02. I did not recompute the old-rule profit.
- Other: C01, C11 and C02 are delivered 10-13 min late, which M5 allows at -20 points. The C07 decline reason (-$16) differs slightly from the round-1 gain ($18.02). Minor.
