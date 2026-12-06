#!/usr/bin/env python3
"""Build Copperleaf month-end receivables report. Follows instructions.md."""
import csv
import sys
from collections import defaultdict
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

# Why: one money type so band sums never drift by a cent.
def D(x):
    return Decimal(str(x))

def money(x):
    return D(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def parse_date(s):
    return datetime.strptime(s.strip(), "%Y-%m-%d").date()

REPO = Path(__file__).resolve().parents[3]
STEP = Path(__file__).resolve().parent  # work/month-end

def load_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def main(run_date_str):
    run_date = parse_date(run_date_str)
    inv_path = REPO / "copperleaf" / "invoices.csv"
    pay_path = REPO / "copperleaf" / "payments-week-44.csv"
    cust_path = REPO / "copperleaf" / "customers.csv"
    policy_path = REPO / "copperleaf" / "policies" / "credit-and-collections-policy.md"
    corr_path = STEP / "corrections.csv"
    out_path = STEP / "october-report.md"

    invoices = load_csv(inv_path)
    payments = load_csv(pay_path)
    customers = {r["customer_id"]: r for r in load_csv(cust_path)}
    corrections = load_csv(corr_path) if corr_path.exists() else []

    # Why: free-text refs like "OCT STATEMENT" only apply when a person confirmed them.
    corr_map = {}
    for row in corrections:
        if row.get("payment_id") and row.get("invoice_no"):
            corr_map[row["payment_id"].strip()] = row["invoice_no"].strip()

    name_to_id = {customers[c]["name"]: c for c in customers}
    disputed_ids = {"INV-4199"}  # policy §6.2 — logged dispute; keep out of bands

    # Why: start from ledger open amount, then apply this week's payments in file order.
    open_inv = {}
    for inv in invoices:
        open_amt = money(D(inv["amount"]) - D(inv["amount_paid"]))
        if open_amt > 0 and inv["status"] != "Paid":
            open_inv[inv["invoice_no"]] = {
                "customer_id": inv["customer_id"],
                "due_date": inv["due_date"],
                "open": open_amt,
                "status": inv["status"],
            }

    unallocated = []
    applied = []

    for p in payments:
        pid = p["payment_id"].strip()
        payer = p["payer_name"].strip()
        amt = D(p["amount"])
        ref = p["reference"].strip()
        cid = name_to_id.get(payer)

        # Correction path: person confirmed this payment pays that invoice.
        if pid in corr_map:
            target = corr_map[pid]
            if target in open_inv and open_inv[target]["customer_id"] == cid:
                apply_amt = min(amt, open_inv[target]["open"])
                if apply_amt > 0:
                    open_inv[target]["open"] = money(open_inv[target]["open"] - apply_amt)
                    applied.append((pid, target, money(apply_amt)))
                    leftover = amt - apply_amt
                    if leftover > 0:
                        unallocated.append((pid, payer, money(leftover), "overpay after correction"))
                    continue
            unallocated.append((pid, payer, money(amt), "correction target missing or wrong customer"))
            continue

        # Standard path: payer must own every invoice number named in the reference.
        tokens = ref.replace(",", " ").split()
        targets = [t for t in tokens if t in open_inv and open_inv[t]["customer_id"] == cid]
        if not targets or cid is None:
            unallocated.append((pid, payer, money(amt), "no matching open invoice for payer/reference"))
            continue

        remaining = amt
        for t in targets:
            if remaining <= 0:
                break
            apply_amt = min(remaining, open_inv[t]["open"])
            if apply_amt > 0:
                open_inv[t]["open"] = money(open_inv[t]["open"] - apply_amt)
                remaining -= apply_amt
                applied.append((pid, t, money(apply_amt)))
        if remaining > 0:
            unallocated.append((pid, payer, money(remaining), "overpay or invoice already fully paid"))

    final = {k: v for k, v in open_inv.items() if v["open"] > 0}
    total_open = money(sum((v["open"] for v in final.values()), D(0)))

    bands = defaultdict(lambda: D(0))
    for inv_no, v in final.items():
        days = (run_date - parse_date(v["due_date"])).days
        v["days"] = days
        if inv_no in disputed_ids:
            bands["Disputed"] += v["open"]
        elif days <= 0:
            bands["Not yet due"] += v["open"]
        elif days <= 30:
            bands["1-30"] += v["open"]
        elif days <= 60:
            bands["31-60"] += v["open"]
        elif days <= 90:
            bands["61-90"] += v["open"]
        else:
            bands["Over 90"] += v["open"]

    unalloc_total = money(sum((u[2] for u in unallocated), D(0)))

    # Five largest balances
    cust_bal = defaultdict(lambda: D(0))
    cust_days = defaultdict(int)
    for inv_no, v in final.items():
        cust_bal[v["customer_id"]] += v["open"]
        if v["days"] > 0:
            cust_days[v["customer_id"]] = max(cust_days[v["customer_id"]], v["days"])
    top5 = sorted(cust_bal.items(), key=lambda kv: kv[1], reverse=True)[:5]

    # §4.1 hold triggers: invoice >60d OR balance >10% over limit
    holds = []
    for inv_no, v in final.items():
        if v["days"] > 60:
            holds.append((v["customer_id"], f"invoice {inv_no} is {v['days']} days overdue (>60)"))
    for cid, bal in cust_bal.items():
        limit = D(customers[cid]["credit_limit"])
        if limit > 0 and bal > limit * D("1.10"):
            holds.append((cid, f"balance {money(bal)} is over 110% of limit {money(limit)}"))
    hold_cids = sorted({h[0] for h in holds})

    # 45-day final-notice stage: 45 <= days < 60 (60 is hold territory)
    final_notice = sorted(
        [(n, v) for n, v in final.items() if 45 <= v["days"] < 60],
        key=lambda kv: kv[1]["days"],
        reverse=True,
    )

    lines = []
    lines.append("# Copperleaf Supply — Month-end receivables report")
    lines.append("")
    lines.append(f"**Run date:** {run_date.isoformat()}")
    lines.append("**Inputs:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (Version 4.0), `work/month-end/corrections.csv`")
    lines.append("**Policy version:** 4.0")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Total open")
    lines.append("")
    lines.append(f"**{total_open}** across {len(final)} open invoices (includes disputed).")
    lines.append("")
    lines.append("## Balances by age")
    lines.append("")
    lines.append("| Band | Amount |")
    lines.append("| --- | --- |")
    for label in ["Not yet due", "1-30", "31-60", "61-90", "Over 90"]:
        lines.append(f"| {label} | {money(bands[label])} |")
    excl = money(sum((bands[k] for k in ["Not yet due", "1-30", "31-60", "61-90", "Over 90"]), D(0)))
    lines.append(f"| **Total excluding disputed** | **{excl}** |")
    lines.append(f"| Disputed (INV-4199, out of bands) | {money(bands['Disputed'])} |")
    lines.append(f"| **Total still open** | **{total_open}** |")
    lines.append("")
    lines.append("## Unallocated payments (policy §8.1 — never applied by guesswork)")
    lines.append("")
    if unallocated:
        lines.append("| Payment | Payer | Amount | Reason |")
        lines.append("| --- | --- | --- | --- |")
        for pid, payer, amt, reason in unallocated:
            lines.append(f"| {pid} | {payer} | {amt} | {reason} |")
        lines.append(f"| **Total unallocated** | | **{unalloc_total}** | |")
    else:
        lines.append("None.")
    lines.append("")
    lines.append("## Five largest balances vs credit limit")
    lines.append("")
    lines.append("| Customer | Balance | Credit limit | % of limit | Oldest days overdue |")
    lines.append("| --- | --- | --- | --- | --- |")
    for cid, bal in top5:
        limit = D(customers[cid]["credit_limit"])
        pct = (bal / limit * 100) if limit else D(0)
        lines.append(
            f"| {customers[cid]['name']} ({cid}) | {money(bal)} | {money(limit)} | {money(pct)}% | {cust_days[cid]} |"
        )
    lines.append("")
    lines.append("## Accounts meeting hold rule (policy §4.1)")
    lines.append("")
    if holds:
        lines.append("| Customer | Trigger |")
        lines.append("| --- | --- |")
        seen = set()
        for cid, why in holds:
            key = (cid, why)
            if key in seen:
                continue
            seen.add(key)
            lines.append(f"| {customers[cid]['name']} ({cid}) | {why} |")
        lines.append("")
        lines.append(f"**Hold candidates:** {', '.join(hold_cids)}. Credit Controller proposes; Finance Manager approves (§4.3).")
    else:
        lines.append("None.")
    lines.append("")
    lines.append("## Invoices at 45-day final-notice stage (45 ≤ days < 60)")
    lines.append("")
    if final_notice:
        lines.append("| Invoice | Customer | Days overdue | Open amount |")
        lines.append("| --- | --- | --- | --- |")
        for n, v in final_notice:
            lines.append(
                f"| {n} | {customers[v['customer_id']]['name']} | {v['days']} | {money(v['open'])} |"
            )
    else:
        lines.append("None.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("*DRAFT — a person checks every figure before Rosa sees it. This worker never sends (policy §5.3).*")
    lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out_path}")
    print(f"Total open: {total_open}")
    print(f"Unallocated: {unalloc_total} ({len(unallocated)} payments)")
    for label in ["Not yet due", "1-30", "31-60", "61-90", "Over 90", "Disputed"]:
        print(f"  {label}: {money(bands[label])}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: build_report.py YYYY-MM-DD")
        sys.exit(1)
    main(sys.argv[1])
