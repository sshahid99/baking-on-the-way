# Review 2026-11-17

VERDICT: FAIL

## verify_plan.py
FAIL. Recomputed profit $278.84, plan claims $328.83. Pieces fresh 246/246, oven peak 48/48, back 8:22.
The plan's own numbers show the error: claimed revenue 636.60 - van 105.14 - oven 124.51 - ingredients 128.12 = 278.83.
That also equals per_oven_profit.medium (278.83). So `claimed.profit` is overstated by $50.00.
The dashboard would tell Rosa the wrong profit.

## Hand check: C09 Cedar Springs Cafe (oldest tray, 11.2 min)
- Trays end 387, 383, 377 (12+12+6 = 30 pieces). Leg C12->C09 departs 381.0 + 7.206 = delivery 388.2 (6:28).
- Tray ages: 1.2, 5.2, 11.2 min. All < 15, so full freshness (share 1.0).
- Wanted-by 390, so on time and no lateness cut.
- Revenue = 30 x $2.70 x 1.0 = $81.00. plan.json revenue_full is $81.00. Difference $0.

## Cleaning vs raw
Raw CSV has 13 lines, and the cleaned file has 13 lines across 9 orders. `declined_at_cleaning` is empty and nothing is missing. Every price matches the raw file, so no C9 flag was needed. The notes ("no peach this week", "gate code", etc.) are not instructions, so no C10 flag was needed. Nothing was changed.

## Rosa's words
C07 is declined by the planner and is not on the route, so there is no conflict. No customer is both declined and routed.

## Sanity
Plan profit is $278.84 (claimed $328.83), against old-rule $38.88. That is more than 3x and more than $150 above. The reason is namable and matches B3: the old rule's first-half trays are stale and it has late/refused stops, and it declines C02 and takes C07. The gap is therefore explained, but the claimed figure is still wrong.

## Concerns
- Plan claims profit $328.83 but the true figure is $278.83. A $50 error in `claimed.profit`, which is likely the planner's profit summation.
- Planned late stops (C01 +12.9, C02 +11.1, C11 +9.9 min, each 20% off) need to be in "Needs your eye" (S13).
