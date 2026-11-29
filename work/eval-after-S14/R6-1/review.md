# Review 2026-11-17: FAIL

- verify_plan.py: PASS. Recomputed profit $278.84 (plan claims $278.83). 246/246 pieces fresh, oven peak 48/48, back 8:22.
- Hand check, stop C09 Cedar Springs (it has the oldest tray, tray 8 ending at 377):
  - C12 left at 381.0 and the leg is 7.206 min, so the van arrives at 388.21. Wanted-by is 390, so it is on time.
  - Oldest tray age = 388.21 - 377 = 11.2 min, which is under 15, so the share is 1.0.
  - Revenue = 30 x $2.70 x 1.0 = $81.00. Plan has revenue_full 81.0, so the difference is $0.
  - Cross-check on revenue: C01 (12.9 min late), C02 (11.1 late) and C11 (9.9 late) each take -20%. That is -19.8, -17.1 and -15.9, or -52.8 in total. 689.40 - 52.80 = 636.60, which matches the claimed revenue.
- Raw to cleaned: the raw file has 14 rows and 10 orders. 9 are cleaned and 1 (O1117-10, C01, C5 after 9 PM) is declined at cleaning. Nothing is missing.
- Cleaned to route: 8 orders are on the route. C07 is in declined_by_planner with a reason. Nothing is missing.
- Prices match raw. No C9 or C10 flags were needed (the notes are harmless).
- **FAIL, Rosa's words (step 4):** Ellum Grind (C01) is in declined_at_cleaning with the reason "Submitted after the 9 PM cutoff. Say no to Ellum Grind." C01's other order (O1117-01, 36 pcs) is on the route as stop 4. The reason does not say that only the add-on is declined and the other order stands (C5c). Rosa would be told to refuse a café she must serve.
- Sanity: $278.83 vs the old rule's $38.88 is more than 3x and more than $150 above it. The reason is nameable. The old rule refused C02, took C07, and delivered stale trays (B3, 33% fresh). This is not suspicious.
- Minor: the plan has 3 late stops (C01, C02, C11), 10 to 13 min late at 20% off. They are legal under M5 and should be listed under S13.
Fix: reword the C01 decline in the cleaning step (C5c) to name O1117-10 (12 apricot add-on) and say the 36-piece order stands.
