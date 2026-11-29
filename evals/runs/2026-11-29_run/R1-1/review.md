# Review 2026-11-17

VERDICT: PASS
- verify_plan.py: PASS. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48, back 8:22.

## Hand check: C09 Cedar Springs Cafe (oldest tray at delivery)
- Trays 6/7/8 end at 387, 383, 377. Leg C12->C09 departs 381.0 + 7.206 = delivery minute 388.2 (6:28). Wanted-by 390, so it is on time.
- Tray ages: 1.2, 5.2 and 11.2 min. The oldest is 11.2 (< 15), so the freshness share is 1.0 with no lateness penalty.
- Revenue: 30 x $2.70 x 1.0 = $81.00. plan.json order revenue_full is $81.00. Difference $0.
- Cross-check: C01, C11 and C02 are 12.9, 9.9 and 11.1 min late (0.8 share each). Lateness cost is $52.80, and $689.40 - $52.80 = $636.60, which equals the claimed revenue.

## Cleaning
- Raw CSV has 13 rows for 9 order ids. The cleaned file has 9 orders and 13 lines, so every row is accounted for. `declined_at_cleaning` is empty.
- Prices in plan.json match the raw prices for every line, and there are no C9 cases.
- Notes ("extra napkins", "gate code 4411", "no peach this week", etc.) are not instructions, so no C10 flag is needed. Flags are empty.

## Rosa's words
- The only declined customer is C07 (declined_by_planner). C07 is not on the route and has one order, so there is no conflict.

## Concerns
- The C07 decline text says "lower profit by $16", but the optimizer round shows a $18.02 gain from declining. This is cosmetic. It may come from a different calculation, but the wording is not checked.
- Three stops are planned late: C01 by 12.9 min, C11 by 9.9 and C02 by 11.1. All are within the 15-min allowance (M5), at 20% off. "246/246 fresh" does not count lateness. These stops need the S13 "Needs your eye" entry.
- Sanity: $278.83 vs old-rule $38.88 is 7.2x and +$240. This is suspicious by the stated threshold, but there is a nameable reason. B3 documents that the old rule refuses late stops and has stale preloaded trays. It also drives wanted-by zig-zag and declines C02 here. +$240 is close to the documented +$231 average. I did not replay the old rule independently.
