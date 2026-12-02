"""Compare the team's lateness rule (M5) with the hard deadline Claude recommended (decision S19).

    python checks/deadline_test.py     -> prints the comparison, writes work/deadline-test.md

Each morning is planned twice from the same cleaned orders, prices and earlier drive times:
  * M5: up to 15 min late is allowed at 20 points off the price; later is refused
  * hard deadline: anything after the wanted-by time is refused, so the planner avoids it
These are PLANNED profits, not simulated results. The grace period is changed only in this script's
memory: it does not change bakery/config.py, the database, any plan or the dashboard. It needs
output/clean/ and output/bakery.db with every morning's run (both git-ignored), so a fresh copy of
the repo cannot reproduce the numbers without them.
"""
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from sqlalchemy import text  # noqa: E402

from bakery import calibrate, config, db, geo, prices  # noqa: E402
from bakery.optimize import optimize  # noqa: E402

EXAMPLE = "2026-11-17"  # the run we present


def plan(day, grace, matrix, price_table):
    """Plan one morning with the given grace period. Saves nothing."""
    config.LATE_GRACE_MIN = grace
    clean = json.loads((config.CLEAN_DIR / f"{day}.json").read_text(encoding="utf-8"))
    orders = {o["customer_id"]: o for o in clean["orders"]}
    drive = calibrate.DriveModel(db.observations_before(day), matrix)
    price, _, _ = prices.prices_for(dt.date.fromisoformat(day), price_table)
    chosen, result, _, _ = optimize(orders, drive, price)
    return {"profit": result["profit"], "oven": chosen["oven"], "stops": len(chosen["route"]),
            "declined": [orders[c]["customer"] for c in chosen["declined"]],
            "late": [(orders[s["customer_id"]]["customer"], s["late_min"])
                     for s in result["stops"] if s["late_min"] > 0]}


def main():
    team_grace = config.LATE_GRACE_MIN
    with db.engine().connect() as c:
        stored = {r[0]: r[1] for r in c.execute(text(
            "select delivery_date, expected_profit from runs where planner = 'planner' order by delivery_date"))}
    if EXAMPLE not in stored:
        sys.exit(f"STOPPED: the database has no run for {EXAMPLE}, so it is not the full history.")
    missing = [d for d in stored if not (config.CLEAN_DIR / f"{d}.json").exists()]
    if missing:
        sys.exit(f"STOPPED: no cleaned orders for {', '.join(missing)}.")

    matrix, (price_table, _) = geo.load_matrix(), prices.load_all()
    soft = {d: plan(d, team_grace, matrix, price_table) for d in stored}
    hard = {d: plan(d, 0, matrix, price_table) for d in stored}
    config.LATE_GRACE_MIN = team_grace

    n = len(stored)
    avg = lambda plans: sum(p["profit"] for p in plans.values()) / n  # noqa: E731
    same = sum(abs(soft[d]["profit"] - stored[d]) < 0.01 for d in stored)
    better = sum(hard[d]["profit"] > soft[d]["profit"] + 0.01 for d in stored)
    equal = sum(abs(hard[d]["profit"] - soft[d]["profit"]) <= 0.01 for d in stored)
    late = lambda plans: sum(len(p["late"]) for p in plans.values())  # noqa: E731
    no = lambda plans: sum(len(p["declined"]) for p in plans.values())  # noqa: E731
    a, b = soft[EXAMPLE], hard[EXAMPLE]
    names = lambda p: ", ".join(p["declined"]) or "nobody"  # noqa: E731

    lines = [
        "# Deadline test: the 15-minute rule (M5) and a hard deadline", "",
        f"Written by `python checks/deadline_test.py` on {dt.date.today()}. These are **planned** profits, not simulated "
        "results. Nothing in the database, plans or dashboard was changed. See decision S19.", "",
        f"## {EXAMPLE}", "",
        "| | Team's rule (M5) | Hard deadline (Claude's recommendation) |", "|---|---|---|",
        f"| Expected profit | ${a['profit']:.2f} | ${b['profit']:.2f} |",
        f"| Oven, stops | {a['oven']}, {a['stops']} | {b['oven']}, {b['stops']} |",
        f"| Say no to | {names(a)} | {names(b)} |",
        f"| Late stops | {len(a['late'])}: " + ", ".join(f"{c} ({m:.0f} min)" for c, m in a["late"]) + f" | {len(b['late'])} |",
        "", f"## All {n} planned mornings ({min(stored)} to {max(stored)})", "",
        "| | Team's rule (M5) | Hard deadline |", "|---|---|---|",
        f"| Average planned profit | ${avg(soft):.2f} | ${avg(hard):.2f} |",
        f"| Orders the planner said no to | {no(soft)} | {no(hard)} |",
        f"| Late stops planned | {late(soft)} | {late(hard)} |", "",
        f"- The hard deadline planned more profit on {better} mornings and the same on {equal}.",
        f"- Check: the 15-minute plans match the profit saved in the database on {same} of {n} mornings.", "",
        "## What this does not show", "",
        "- It was run after the team chose M5 (2026-11-18), so it is **not** why the team chose it.",
        "- It does not measure how cafés feel about late deliveries, or whether they would stop ordering.",
        "- The planner improves a plan step by step, so neither plan is guaranteed to be the best possible.",
        "- The orders and traffic are made up.", ""]
    out = "\n".join(lines)
    (ROOT / "work" / "deadline-test.md").write_text(out, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
