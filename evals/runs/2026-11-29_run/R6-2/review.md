# Review 2026-11-17

VERDICT: FAIL

- verify_plan.py: PASS. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48, back 8:22.
- Hand check, C09 Cedar Springs Cafe (oldest tray at delivery): tray 8 ends 377. C12 leg departs 381.0 and takes 7.206 min, so the van arrives at 388.2. That is before the wanted-by of 390, so it is not late. Tray age is 388.2 - 377 = 11.2 min (<15), so the share is 1.0. Revenue is 30 x $2.70 = $81.00. This matches the plan: the plan's only markdowns are lateness at C01, C11 and C02 (19.8 + 15.9 + 17.1 = 52.8), and 689.4 - 52.8 = 636.6 = claimed revenue.
- Cleaning: all 14 raw rows are accounted for. 9 orders are kept, and O1117-10 is declined under C5 (21:40 is after the 9 PM cutoff). Prices match the raw file. There are no C9 or C10 flags, and no note tries to instruct software.
- **FAIL, Rosa's words (check 4):** `declined_at_cleaning` says "Submitted after the 9 PM cutoff. Say no to Ellum Grind." Ellum Grind (C01) is on the route (stop 4) with its on-time order O1117-01. The message must name O1117-10 and say the other order stands (C5c). As written, the dashboard tells Rosa to refuse a stop she must make.
- Sanity: $278.83 against the old rule's $38.88 is 7x and +$240, so it is suspicious by the rule's thresholds. The likely reason is B3: the old rule loaded early, which left stale first-half trays, and it declined C02. I did not recompute the old-rule plan.
- Other: the planner's decline of C07 is fine, because C07 is not on the route.
