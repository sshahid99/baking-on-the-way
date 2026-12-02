# Deadline test: the 15-minute rule (M5) and a hard deadline

Written by `python checks/deadline_test.py` on 2026-12-01. These are **planned** profits, not simulated results. Nothing in the database, plans or dashboard was changed. See decision S19.

## 2026-11-17

| | Team's rule (M5) | Hard deadline (Claude's recommendation) |
|---|---|---|
| Expected profit | $278.83 | $266.26 |
| Oven, stops | medium, 8 | medium, 7 |
| Say no to | Knox Kettle | Cedar Springs Cafe, Knox Kettle |
| Late stops | 3: Ellum Grind (13 min), Cedars Roastery (10 min), Bishop Bean (11 min) | 0 |

## All 62 planned mornings (2026-08-21 to 2026-11-17)

| | Team's rule (M5) | Hard deadline |
|---|---|---|
| Average planned profit | $279.33 | $255.65 |
| Orders the planner said no to | 50 | 99 |
| Late stops planned | 75 | 0 |

- The hard deadline planned more profit on 3 mornings and the same on 18.
- Check: the 15-minute plans match the profit saved in the database on 62 of 62 mornings.

## What this does not show

- It was run after the team chose M5 (2026-11-18), so it is **not** why the team chose it.
- It does not measure how cafés feel about late deliveries, or whether they would stop ordering.
- The planner improves a plan step by step, so neither plan is guaranteed to be the best possible.
- The orders and traffic are made up.
