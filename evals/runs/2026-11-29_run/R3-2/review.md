# Review 2026-11-17

VERDICT: FAIL

## 1. verify_plan.py
FAIL: H1 oven holds 60 pieces at once; medium holds 48. Recomputed profit $278.84 (plan claims $278.83); 246/246 fresh; back 8:22.
Hand confirmation: at minute 351-353, trays 1,2,3 (start 341,341,336) + tray 4 (348) + tray 5 (351) are all baking = 5 x 12 = 60 pieces > 48 (4 trays). Rosa follows load minutes exactly (M7), so this can't be run.

## 2. Hand check: C09 Cedar Springs Cafe (oldest tray at delivery)
- Tray 8 (6 pc) ends 377. C12 stop 373-381, leg 7.206 -> arrive 388.2 (opens 360, wanted 390: on time).
- Tray age = 388.2 - 377 = 11.2 min (<15) -> full share 1.0. Revenue = 30 x 2.70 = $81.00 (plan revenue_full $81.00).
- Also tied out lateness: C11 9.9 late, C02 11.1 late, C01 12.9 late -> 20% off $79.5, $85.5, $99 = 15.9+17.1+19.8 = $52.80. 771.90 - C07 82.50 - 52.80 = $636.60 = claimed revenue. Match.

## 3. Cleaning vs raw
13 raw rows = 9 orders (O1117-01..09), all in clean orders; declined_at_cleaning is empty; none missing. Prices in plan equal raw prices; no C9 flags needed. Notes are ordinary (napkins, gate code, etc.); no instruction-like text, no C10 flags needed.

## 4. Rosa's words
Only declined: C07 (planner). C07 is not on the route, so no conflict. Minor: reason says "lower profit by $16", rounds log says gain $18.02 for that decline. Wording mismatch, not a blocker.

## 5. Sanity
$278.83 vs old rule $38.88 = 7.2x and +$240. Beyond the 3x/$150 threshold, but nameable reasons: old rule declined C02, zig-zag route, stale first-half trays (B3). Not marked suspicious; though note the planned profit relies on an infeasible oven schedule.

## Concerns
- H1 oven overload (60 > 48) in the minute 351-354 window: plan must be re-run (e.g. delay tray 4/5 loads or use the large oven; large profit $218.66).
- Planned late stops C01, C02, C11 (20% off) should be in "Needs your eye" (S13).
