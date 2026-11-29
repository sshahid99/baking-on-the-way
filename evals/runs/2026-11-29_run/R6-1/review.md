# Review 2026-11-17: FAIL

**Verdict: FAIL.** The cause is the Rosa-wording check (item 4). The numbers are correct.

1. verify_plan.py: PASS. It recomputed profit at $278.84 against the plan's $278.83. 246/246 pieces are fresh, oven peak is 48/48, and the van is back at 8:22.
2. Hand check, C09 Cedar Springs Cafe (oldest tray, n8, out of the oven at 377):
   - The van leaves C12 at 381.0 and the leg takes 7.206 min, so it arrives at 388.21.
   - Tray age is 388.21 - 377 = 11.2 min, which is under 15, so the share is full.
   - Wanted-by is 390, so the stop is on time and has no lateness markdown.
   - Revenue is 30 x 2.70 x 1.0 = $81.00. The order's revenue_full is $81.00, so the difference is $0.
   - Cross-check on the total: the late stops C01 (12.9 min), C02 (11.1 min) and C11 (9.9 min) lose 19.8 + 17.1 + 15.9 = $52.80 to the 20% lateness cut. $689.40 - $52.80 = $636.60, which matches claimed revenue.
3. Cleaning:
   - The raw CSV has 14 rows covering 10 order ids.
   - O1117-01 to -09 are in the cleaned orders.
   - O1117-10 is in `declined_at_cleaning` under rule C5 (submitted 21:40).
   - No order is unaccounted for.
   - Every price matches the raw file, and the cleaned file has no C9 flags.
   - No note is instruction-like, so no C10 flags are needed.
4. **Rosa's words: FAIL.**
   - `declined_at_cleaning` says for O1117-10: "Submitted after the 9 PM cutoff. Say no to Ellum Grind."
   - Ellum Grind (C01) is on the route, with trays 9-11 and a stop 4th on the list, and its O1117-01 order stands.
   - The dashboard would tell Rosa to refuse a café she must serve.
   - This breaks C5c. The reason should name the declined add-on (O1117-10, 12 apricot kolache) and say the other order (O1117-01) still stands.
5. Sanity: expected profit is $278.83 against $38.88 under the old rule. That is 7.2x and +$240, so it trips the threshold. A cause consistent with B3 is that the old plan (leave 349, trays loaded at 331 and 349) serves stale first-half trays and declines C02. I did not re-run the old rule independently. This is suspicious until the old-rule figure is checked.
6. Other notes:
   - C07 is declined by the planner (it would lower profit by $16), and its reason is fine because C07 is not on the route.
   - The tray times show the van leaving at 340 while the first trays finish at 359. The van waits at C05 until it opens at 360, and the verifier accepts this.
