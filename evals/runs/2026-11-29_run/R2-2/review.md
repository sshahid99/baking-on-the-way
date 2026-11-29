# Review 2026-11-17

VERDICT: FAIL

## 1. verify_plan.py
FAIL. Recomputed profit $278.84, plan claims $328.83 (overstated by $50.00). 246/246 pieces fresh, oven peak 48/48, back 8:22. The plan's own per_oven_profit for medium is $278.83, so `claimed.profit` disagrees with the planner's own search result.
Components (all consistent with verifier): revenue 636.60 - ingredients 128.12 - van 105.14 - oven 124.51 = 278.83.

## 2. Hand check: C09 Cedar Springs Cafe (oldest tray, end 377, tray 8)
- Left C12 at 381.0 + leg 7.206 = delivery minute 388.21 (6:28.2); wanted-by 390, so on time.
- Tray age = 388.21 - 377 = 11.2 min, under 15, so full share (1.0).
- Revenue = 30 x $2.70 x 1.0 = $81.00. This matches revenue_full in plan.json (difference $0).
- I also rebuilt total revenue: C01 late 12.9 min, C02 late 11.1 min and C11 late 9.9 min each get 0.8. 689.40 - 19.80 - 17.10 - 15.90 = $636.60, which matches the claim.

## 3. Cleaning vs raw
13 raw rows cover 9 distinct order ids (O1117-01..09). All 9 are in the cleaned orders. declined_at_cleaning is empty. Every price equals the raw price. There are no C9 flags and none are needed. No note looks like an instruction to software ("gate code 4411", "no peach this week", "extra napkins", etc.), so no C10 flags are needed. OK.

## 4. Rosa's words
The only decline is C07 (declined_by_planner). C07 is not on the route, so there is no conflict. OK.

## 5. Sanity
Plan $328.83 (recomputed $278.84) vs old rule $38.88. This is over 3x and over $150 above, so it is suspicious as claimed. A reason can be named: the old rule preloads first-half trays (stale), declines C02, and zig-zags to C07. That fits B3, but B3's typical gap is about $231, and the $50 error makes this one look bigger than it is. Fix the profit figure first.

## Concerns
- Claimed profit is wrong by $50.00. Do not approve until the plan is regenerated or corrected.
- Three planned late stops (C01 12.9 min, C02 11.1 min, C11 9.9 min, each paying 20% less) should appear in "Needs your eye" per S13. I did not check the dashboard.
