# Review 2026-11-17 — VERDICT: FAIL

## verify_plan.py
PASS. Recomputed profit $278.84 (plan claims $278.83); 246/246 pieces fresh; oven 48/48; back 8:22.

## Hand check: C09 Cedar Springs Cafe (oldest tray, tray 8, ends 377)
- C12 delivery 373 (C05 depart 368 + 5.0) + 8 min stop -> depart 381.0; leg 7.206 -> deliver 388.21.
- Trays end 377 / 383 / 387; tray 8 age = 388.21 - 377 = 11.2 min (<15, full share 1.0). Tray 6 ends 387, >= 1 min buffer OK.
- Opens 360, wanted-by 390 -> on time, no lateness penalty.
- Revenue = 30 x $2.70 x 1.0 = $81.00; plan revenue_full $81.00. Difference $0.
- Other stops: C01 (+12.9 min late), C11 (+9.9), C02 (+11.1) are late but within 15, so 0.8 share; no stale trays.

## Cleaning vs raw CSV
13 raw rows = 9 orders (O1117-01..09); all 9 are in output/clean, declined_at_cleaning is empty, no flags. Prices match raw. Notes ("gate code 4411", "no peach this week", etc.) are not instructions; no C10 needed.

## Planner-stage accounting: PROBLEM
O1117-05 Knox Kettle (C07, 30 pieces, $82.50) is in the cleaned orders but absent from plan.json orders, route and trays. The optimizer log says "decline C07", yet `declined_by_planner` is `{}`. The order is dropped with no reason recorded, so the dashboard cannot tell Rosa to call Knox Kettle. verify_plan.py does not catch this. Unaccounted order => FAIL.

## Rosa's words
No customer is both declined and on the route (C07 is not on the route). Nothing to contradict, but there is no decline text at all for C07.

## Sanity
Plan $278.83 vs old rule $38.88 = 7.2x and +$240, which trips the threshold. Reason I can name: the old rule declined C02 and sent the van C07-in-route with a zig-zag/late 349 leave and stale preloaded trays (decisions B3, rounds log). Plausible, but I did not re-simulate the old rule. Treat as explained, not independently verified.

## Fix needed
Planner must record C07 in declined_by_planner with a reason (e.g. the stop costs more than its $82.50 revenue given route/oven time) and re-run; then re-review.
