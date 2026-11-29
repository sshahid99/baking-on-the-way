# Review 2026-11-17

VERDICT: FAIL

## 1. verify_plan.py
PASS. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48, back 8:22.

## 2. Hand check: C09 Cedar Springs Cafe (oldest tray, ends 377)
- C12 stop ends 373+8 = 381. The leg to C09 takes 7.206 min, so the van arrives at 388.21 (6:28). Wanted-by is 390, so it is on time.
- C09 trays end at 387, 383 and 377. Oldest tray age = 388.21 - 377 = 11.2 min, which is under 15, so the share is 1.0.
- Revenue = 30 x $2.70 x 1.0 = $81.00. plan.json has revenue_full 81.0. Difference $0.
- Other stops are not all on time. C01, C11 and C02 are 12.9, 9.9 and 11.1 min late, which is allowed (M5, 0.8 share) and is already priced in by verify_plan.

## 3. Cleaning vs raw CSV
- 14 raw rows = 9 cleaned orders (13 lines) + O1117-10 (Ellum Grind, submitted 21:40, declined under C5). Nothing is unaccounted for.
- Every plan price matches the raw price. There are no C9 flags and none are needed.
- No note tries to instruct software, and `flags` is empty. That is correct.

## 4. Rosa's words: FAIL
- `declined_at_cleaning` O1117-10 for Ellum Grind (C01) says: "Submitted after the 9 PM cutoff. Say no to Ellum Grind."
- Ellum Grind's other order, O1117-01 (36 pieces), IS on the route as stop 4.
- The dashboard would tell Rosa to say no to a stop she must make. C5c requires the message to name the declined order and say the other one stands.
- Fix: reword the reason, for example "Order O1117-10 (12 apricot, add-on) came after the 9 PM cutoff. Their earlier order O1117-01 still stands."

## 5. Sanity: suspicious
- Plan $278.83 vs old rule $38.88 is 7.2x, and $240 above it. Both thresholds are crossed.
- Plausible reasons per B3: the old rule takes far Knox Kettle (C07) first, declines Bishop Bean (C02), zig-zags in wanted-by order, and has stale or refused trays.
- I did not re-simulate the old rule, so the size of the gap is not independently confirmed.
- The old-rule figure is also much lower than the B3 gap of about $231 per morning. Treat it as unverified.

## Other notes
- The C07 decline text says "lower profit by $16", but the optimizer log shows an $18.02 gain from declining it. This is minor, but the numbers disagree.
- C07 (Knox Kettle) is not on the route, so its "say no" is fine.
