# Review 2026-11-17 — VERDICT: FAIL

## 1. verify_plan.py: FAIL
- H1: oven holds 60 pieces at once; medium holds 48 (M6: medium = 4 trays of 12). I confirmed it from plan.json: at minute 351 (5:51) trays 1, 2 (341-359), 3 (336-354), 4 (348-366) and 5 (351-369) are all in the oven. That is 5 trays and 60 pieces, and it stays at 60 through minute 353.
- Recomputed profit $278.84 (plan claims $278.83). All 246 pieces are fresh. Back at 8:22.

## 2. Hand check: stop C09 Cedar Springs Cafe (oldest tray at delivery)
- Trays 6, 7, 8 end at 387, 383 and 377. Leg C12->C09 departs 381.0 and takes 7.206 min, so the van arrives at 388.21 (6:28). That is after every tray end + 1 min.
- Oldest tray is #8, which came out at 377, so its age is 388.21 - 377 = 11.2 min (< 15, full price).
- Wanted by 390 (6:30), delivered 388.2, so it is on time. Freshness share is 1.0.
- Revenue: 30 x $2.70 x 1.0 = $81.00, which equals the order's revenue_full. This matches the plan.
- Whole-plan cross-check: delivered full value $689.40. Lateness at 0.8 applies to C01 (12.9 min late), C11 (9.9 late) and C02 (11.1 late), which takes off $19.80 + $15.90 + $17.10 = $52.80. The result is $636.60, which equals the claimed revenue.

## 3. Cleaning vs raw CSV: OK
- The raw file has 13 rows (lines) for 9 orders. The cleaned file has 9 orders with 13 lines, and each qty and price matches the raw file. `declined_at_cleaning` is empty and no order is missing.
- No C9 price change was needed, since all prices are in range and equal the raw prices.
- The notes ("extra napkins", "gate code 4411", "no peach this week", "leave with barista", "back door please") are not instructions to software. No C10 flag was needed and none was raised.

## 4. Rosa's words: OK
- The only declined customer is C07 Knox Kettle (declined_by_planner). C07 is not on the route and has one order, so the reason does not conflict with a stop Rosa must make.

## 5. Sanity: suspicious, partly explained
- Plan $278.83 vs old rule $38.88 is 7.2x, and the gap is +$240. Both thresholds are exceeded.
- Reasons I can name: the old rule declines C02, and its first-half trays are preloaded early (B2/B3). It also zig-zags through C07 and delivers late. I did not re-simulate the old rule.
- The gap is in line with the +$231 typical gap in B3, but it is still worth Rosa's attention.

## Concerns
- H1 breach (oven peak 60 vs 48). The plan cannot be run as written. Trays 1-5 must be re-staggered, or a large oven used. The planner's own check missed this.
- The plan's oven rule needs a fix in the planner. It looks like it allows 5 trays at once in the medium oven.
- Also worth checking: trays are baked well before they are needed. For example, trays 18-21 end at 479 but the van arrives at 447.7 and waits about 32 min for them. That is allowed, but the van cost during the wait is a waste.
- Planned-late stops (C01, C11, C02) pay 20% less. The dashboard's "Needs your eye" should list them (S13).
