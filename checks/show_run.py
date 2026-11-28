"""Show what one morning put into the database, in plain words (for the presentation).

    python checks/show_run.py 2026-11-17

Reads output/bakery.db (or the DATABASE_URL database) through bakery/db.py. Read-only.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sqlalchemy import text  # noqa: E402

from bakery import db  # noqa: E402


def hhmm(m):
    m = int(round(m))
    return f"{m // 60}:{m % 60:02d}"


def main(date):
    with db.engine().connect() as c:
        q = lambda sql, **k: c.execute(text(sql), k).mappings().all()  # noqa: E731
        runs = q("select * from runs where delivery_date = :d order by planner desc", d=date)
        if not runs:
            sys.exit(f"No run stored for {date}.")
        print(f"Database: {db.where()}\n")
        print(f"Table runs ({len(runs)} rows for {date}):")
        for r in runs:
            who = "planner " if r["planner"] == "planner" else "old way "
            print(f"  {who} status={r['status']:<9} oven={r['oven']:<6} leave={hhmm(r['leave_min'])} "
                  f"pieces={r['pieces']} expected_profit=${r['expected_profit']:.2f}")
        planner = next(r for r in runs if r["planner"] == "planner")
        orders = q("select customer, pieces, status, reason from orders where delivery_date = :d order by customer", d=date)
        print(f"\nTable orders ({len(orders)} rows):")
        for o in orders:
            extra = f"  <- {o['reason']}" if o["status"] != "accepted" else ""
            print(f"  {o['customer']:<28} {o['pieces']:>3} pcs  {o['status']}{extra}")
        stops = q("select s.seq, c.name, s.planned_deliver, s.wanted_by, s.pieces, s.expected_revenue "
                  "from stops s join customers c on c.customer_id = s.customer_id "
                  "where s.run_id = :r order by s.seq", r=planner["id"])
        print(f"\nTable stops ({len(stops)} rows, planner):")
        for s in stops:
            late = s["planned_deliver"] - s["wanted_by"]
            note = f"  {late:.0f} min late" if late > 0.5 else ""
            print(f"  {s['seq']}. {s['name']:<28} deliver {hhmm(s['planned_deliver'])} (wanted {hhmm(s['wanted_by'])})"
                  f"  {s['pieces']:>3} pcs  ${s['expected_revenue']:.2f}{note}")
        n_trays = q("select count(*) as n from tray_loads where run_id = :r", r=planner["id"])[0]["n"]
        n_rounds = q("select count(*) as n from optimizer_rounds where delivery_date = :d", d=date)[0]["n"]
        print(f"\nTable tray_loads: {n_trays} rows, table optimizer_rounds: {n_rounds} rows")
        print(f"Sum of stop pieces: {sum(s['pieces'] for s in stops)}; planner expected profit ${planner['expected_profit']:.2f}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python checks/show_run.py <YYYY-MM-DD>")
    main(sys.argv[1])
