# Review 2026-11-17: FAIL

- verify_plan.py: FAIL. H1: oven peak 60 pieces, medium holds 48. At minute 351-354 trays 1,2,3,4,5 are in together (5 x 12). Recomputed profit $278.84 (plan claims $278.83).
- Hand check, C09 Cedar Springs Cafe (oldest tray, #8 ends 377): leg C12->C09 departs 381.0 + 7.206 = arrives 388.21, wanted-by 390, so on time. Tray age 388.21 - 377 = 11.2 min (<15), full share. Revenue 30 x $2.70 x 1.0 = $81.00. This matches the plan (claimed total revenue $636.60 = $689.40 list minus 20% on late C01, C11, C02, which also agrees).
- Cleaning: 13 raw rows = 9 orders, all cleaned, 0 declined at cleaning, no flags. Raw prices equal plan prices. No instruction-like notes.
- Raw -> route: 8 on route (C05, C12, C09, C01, C11, C02, C06, C08) + C07 in declined_by_planner = 9 of 9 accounted for. C07 is not on the route, so Rosa's words are consistent.
- Sanity: old-rule profit $38.88 vs $278.83 is more than 3x and more than $150 above. The old rule refused C02 and had stale trays (decisions B3), so there is a nameable reason. Note that part of the planner's gain comes from a plan that overloads the oven.
- Concern: three stops are planned late (C01 12.9 min, C11 9.9, C02 11.1), allowed under M5, but they need to be told in "Needs your eye" (S13).
