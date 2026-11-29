# Review 2026-11-17 — VERDICT: FAIL

- verify_plan.py: PASS, recomputed $278.84 vs claimed $278.83. BUT its H8 loop only iterates `plan.json["orders"]`, which has 8 orders; the cleaned file has 9. So the check cannot see the missing one.
- **Unaccounted order:** O1117-05 Knox Kettle (C07, 30 pcs, $82.50) is in the cleaned orders, not in `declined_at_cleaning` (empty), not on the route, not in plan.json `orders`, and `declined_by_planner` is `{}`. The planner's own rounds log says "decline C07" (+$18.02), so it dropped the order without recording it. H8 is violated and Rosa would not be told.
- Hand check, C05 Lakewood Perk (oldest tray, #3 ends 354; #1/#2 end 359): curb = 340 + 10.963 = 350.96. Trays ready at 359+1 = 360, opens 360, so delivery = 360. Wanted-by is 360, so late = 0. Ages: tray 3 = 6 min, trays 1/2 = 1 min, all < 15, so share = 1.0. Revenue = 36 × $2.90 × 1.0 = $104.40, which equals revenue_full in plan.json. Per-stop revenue is not stored in the plan. The total is covered by the verifier.
- Cleaning: raw has 13 rows = 9 orders (O1117-01..09); all 9 are in the cleaned file. Prices match raw. Notes are benign (napkins, gate code, etc.). There are no C9 or C10 flags and none are needed.
- Rosa's words: no customer is both declined and routed. The problem is that C07 is declined without being recorded.
- Sanity: $278.83 vs old-rule $38.88 is 7x and +$240. This is **suspicious**. The old plan declined C02 and routed C07, but I could not name a concrete reason (e.g. refused trays) from the files. The planner should explain it.
