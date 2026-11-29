# Review 2026-11-17

**VERDICT: PASS**

- verify_plan.py: PASS. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48, back 8:22.
- Hand check, Cedar Springs Cafe (C09), the stop with the oldest tray at delivery (tray 8 ends 377):
  - Previous stop C12 delivered at 373 and left at 381.0. Curb = 381.0 + 7.206 = 388.21.
  - Opens at 360 and the last tray ends at 387, so ready = 388. Delivery = max(388.21, 360, 388) = 388.2.
  - Late = 388.2 - 390 = 0, so no lateness penalty. Oldest tray (377) age = 11.2 min, under 15, so share = 1.0.
  - Revenue = 30 x $2.70 x 1.0 = $81.00. Plan revenue_full is $81.00. Difference $0.
  - The plan's next departure, 396.21 = 388.21 + 8, agrees.
- Whole-route revenue: $689.40 at full price. Markdowns: C01 late 12.9 min (-$19.80), C02 late 11.1 min (-$17.10), C11 late 9.9 min (-$15.90). That gives $636.60, which matches the claim.
- Cleaning: the raw CSV has 13 rows and 9 orders (C01, C02, C05, C06, C07, C08, C09, C11, C12). All 9 are in the cleaned file, and `declined_at_cleaning` is empty. No plan price differs from the raw price, so no C9 flag is needed. The notes ("extra napkins", "gate code 4411", "no peach this week", "leave with barista", "back door please") are not instructions to software, so no C10 flag is needed. Nothing changed.
- Rosa's words: C07 (Knox Kettle) is the only declined customer. It is not on the route, and no order is declined at cleaning, so there is no conflict. Its reason ("wanted by 7:00, earliest 7:32 without making others late, -$16") is consistent with its 420 wanted-by.
- Sanity: $278.83 is 7.2x the old-rule $38.88, and the gap is $240, so both thresholds are exceeded. I name the reason as decisions.md B3 plus old_rule_plan. The old rule declines C02, takes C07 and zig-zags in wanted-by order. Its first-half trays are preloaded 18 min before leaving, and its second-half trays are loaded at 402/420/438. B3 records a gap of about +$231 per morning for these causes. I did not recompute the old-rule profit independently, because verify_plan.py doesn't cover it. Flag it as a figure to treat with care, not as a failure.
