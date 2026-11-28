"""Generates the five synthetic CSV files for task j8ehc918 (Working Capital Due Diligence).
Target: Meridian Supply Co. (fictional distributor). Reference (closing proxy) date: 2025-12-31.
Run: python scripts/generate_data.py   (writes to inputs/)
All planted issues are documented in the README, section "Lo que tienen los datos".
"""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(918)
OUT = Path(__file__).resolve().parent.parent / "inputs"
REF = pd.Timestamp("2025-12-31")

# ---------------------------------------------------------------- accounts_receivable.csv
cust = ["Alder Creek Builders", "Bayline Contractors", "Cobalt Facilities", "Dunmore Hardware", "Eastgate Property Mgmt",
        "Fairview Schools District", "Granite Peak Construction", "Harlow Industrial", "Ironwood Homes", "Juniper Hotels",
        "Kingsley Medical Centers", "Larkspur Retail", "Maple Row Developments", "Northfield Utilities"]
rows = []
n = 0
def inv(customer, amount, days_overdue, status, last_payment, terms=45):
    global n
    n += 1
    due = REF - pd.Timedelta(days=int(days_overdue))
    rows.append(dict(invoice=f"INV-25-{1000 + n * 7}", customer=customer,
                     invoice_date=(due - pd.Timedelta(days=terms)).date(), due_date=due.date(),
                     amount=round(float(amount), 2), days_overdue=int(days_overdue), status=status,
                     last_payment=last_payment))
# normal book: current and slightly overdue invoices
for k in range(22):
    c = cust[k % len(cust)]
    d = int(rng.choice([-40, -31, -22, -15, -8, -3, 0, 6, 12, 19, 27, 34, 41, 52, 63]))
    inv(c, rng.integers(60, 240) * 1000 + rng.integers(0, 99) * 10, d, "open", "2025-12-" + str(rng.integers(10, 30)))
# planted over-90 population
inv("Halvorsen Retail Group", 148200, 159, "insolvent", "2025-06-30")
inv("Halvorsen Retail Group", 63950, 128, "insolvent", "2025-06-30")
inv("Pinecrest Hospitality", 74300, 112, "disputed", "2025-08-14")
inv("State Transit Authority", 118500, 104, "slow_payer", "2025-12-19")
inv("State Transit Authority", 96250, 95, "slow_payer", "2025-12-19")
inv("Dunmore Hardware", 22480, 97, "open", "2025-12-05")
ar = pd.DataFrame(rows).sort_values("due_date").reset_index(drop=True)

# ---------------------------------------------------------------- inventory_valuation.csv
cats = {"Fasteners": (0.4, 3.5), "Fittings": (2.5, 18), "Valves": (18, 140), "Electrical": (6, 90), "Tools": (25, 220), "Safety": (4, 45)}
inv_rows = []
s = 0
for cat, (lo, hi) in cats.items():
    for k in range(6):
        s += 1
        cost = round(float(rng.uniform(lo, hi)), 2)
        qty = int(rng.integers(300, 9000) if cost < 20 else rng.integers(80, 1400))
        inv_rows.append(dict(sku=f"SKU-{3000 + s * 11}", description=f"{cat} item {k + 1}", category=cat, qty=qty,
                             unit_cost=cost, units_sold_12m=int(qty * rng.uniform(2.5, 7)),
                             last_sale=str((REF - pd.Timedelta(days=int(rng.integers(1, 25)))).date()),
                             net_price=round(cost * float(rng.uniform(1.18, 1.45)), 2)))
planted = [
    dict(sku="SKU-4120", description="LX-200 legacy controller (discontinued)", category="Electrical", qty=410, unit_cost=145.00,
         units_sold_12m=0, last_sale="2024-09-17", net_price=38.00),
    dict(sku="SKU-4137", description="G-series gasket kit (superseded)", category="Fittings", qty=1250, unit_cost=18.40,
         units_sold_12m=0, last_sale="2024-11-02", net_price=6.10),
    dict(sku="SKU-4151", description="Copper fitting 22mm", category="Fittings", qty=3800, unit_cost=7.85,
         units_sold_12m=14200, last_sale="2025-12-29", net_price=7.10),
    dict(sku="SKU-4166", description="Custom enclosure batch (cancelled order)", category="Electrical", qty=160, unit_cost=412.50,
         units_sold_12m=0, last_sale=None, net_price=np.nan),
    dict(sku="SKU-4178", description="M-90 spare motor", category="Tools", qty=85, unit_cost=260.00,
         units_sold_12m=0, last_sale="2024-12-11", net_price=295.00),
]
iv = pd.DataFrame(inv_rows + planted)
iv["value"] = (iv.qty * iv.unit_cost).round(2)
iv = iv[["sku", "description", "category", "qty", "unit_cost", "value", "units_sold_12m", "last_sale", "net_price"]]

# ---------------------------------------------------------------- accounts_payable.csv
sup = ["Arden Steel Supply", "Bristow Valves Ltd", "Calder Electrical", "Delta Maintenance", "Everline Plastics",
       "Foxhall Tools", "Greystone Fasteners", "Harbor Point Properties", "Kestrel Packaging", "NorthFreight Logistics"]
ap_rows = []
b = 0
def bill(supplier, amount, service_month, entered, days_overdue, note="standard terms"):
    global b
    b += 1
    due = REF - pd.Timedelta(days=int(days_overdue))
    ap_rows.append(dict(bill=f"B-{5200 + b * 3}", supplier=supplier, service_month=service_month,
                        invoice_date=str((due - pd.Timedelta(days=30)).date()), entered=entered,
                        due_date=str(due.date()), amount=round(float(amount), 2), days_overdue=int(days_overdue), note=note))
for k in range(24):
    sp = sup[k % 8]
    d = int(rng.choice([-25, -18, -12, -6, -2, 0, 4, 9, 15, 21]))
    ent = str((REF - pd.Timedelta(days=int(rng.integers(5, 40)))).date())
    bill(sp, rng.integers(20, 160) * 1000 + rng.integers(0, 99) * 10, ent[:7], ent, d)
bill("Arden Steel Supply", 128400, "2025-10", "2025-10-20", 66, "extended terms agreed: 90 days")
bill("Kestrel Packaging", 61800, "2025-10", "2025-10-12", 74, "on hold: damaged shipment, credit note requested")
bill("NorthFreight Logistics", 38750, "2025-12", "2026-01-09", 0, "December freight")
bill("Delta Maintenance", 46900, "2025-12", "2026-01-14", 0, "December repair works")
bill("Calder Electrical", 12400, "2026-01", "2026-01-06", 0, "January service contract")
ap = pd.DataFrame(ap_rows)
ap.loc[ap.entered.gt("2025-12-31"), "days_overdue"] = 0

# ---------------------------------------------------------------- operating_expenses.csv
months = pd.period_range("2024-01", "2025-12", freq="M").astype(str)
vendors = [("Harbor Point Properties", "Rent", 42000, 0), ("NorthFreight Logistics", "Freight", 34000, 0.10),
           ("Brightline Security", "Security", 14200, 0), ("Coastal Utilities", "Utilities", 9800, 0.15),
           ("Vantage IT Services", "IT", 11500, 0.05), ("Crest Media", "Marketing", 18000, 0.25),
           ("Delta Maintenance", "Maintenance", 7600, 0.30)]
op = []
for t, mth in enumerate(months):
    for v, cat, base, vol in vendors:
        if mth == "2025-12" and v in ("NorthFreight Logistics", "Brightline Security"):
            continue  # planted: December cost not booked
        amt = base * (1 + 0.04 * (t >= 12)) * (1 + vol * float(rng.uniform(-1, 1)))
        if v == "Brightline Security":
            amt = 14200.0
        op.append(dict(month=mth, vendor=v, category=cat, amount=round(amt, 2)))
oe = pd.DataFrame(op)

# ---------------------------------------------------------------- monthly_balance_sheets.csv
seas_ar = np.array([0.90, 0.88, 0.93, 0.96, 0.99, 1.01, 0.98, 1.00, 1.05, 1.09, 1.13, 1.12])
seas_in = np.array([0.94, 0.93, 0.96, 0.98, 1.00, 1.02, 1.04, 1.08, 1.12, 1.13, 1.06, 1.00])
seas_ap = np.array([0.93, 0.92, 0.96, 0.98, 1.00, 1.01, 1.03, 1.06, 1.10, 1.11, 1.07, 1.03])
ar_dec = ar.amount.sum()
inv_dec = iv.value.sum() + 86400            # planted: 86,400 in the balance sheet without SKU support
ap_dec = ap.amount[ap.entered.le("2025-12-31")].sum()
bs = []
for t, mth in enumerate(months):
    mi, g = t % 12, (1.0 if t < 12 else 1.085)
    noise = lambda: 1 + float(rng.uniform(-0.015, 0.015))
    bs.append(dict(month=mth,
                   cash=round(float(rng.uniform(0.9, 1.6)) * 1e6, 2),
                   ar=round(ar_dec / 1.085 / seas_ar[11] * seas_ar[mi] * g * noise(), 2),
                   inventory=round(inv_dec / 1.085 / seas_in[11] * seas_in[mi] * g * noise(), 2),
                   prepaids=round(float(rng.uniform(150, 205)) * 1000, 2),
                   ap=round(ap_dec / 1.085 / seas_ap[11] * seas_ap[mi] * g * noise(), 2),
                   accrued=round(float(rng.uniform(380, 440)) * 1000, 2),
                   short_term_debt=round((1.8 - 0.05 * (t // 3)) * 1e6, 2)))
bs = pd.DataFrame(bs)
bs.loc[bs.month.eq("2025-06"), "ar"] += 712500     # planted: one-off bulk order billed June-2025, collected July
last = bs.month.eq("2025-12")
bs.loc[last, ["ar", "inventory", "ap"]] = [round(ar_dec, 2), round(inv_dec, 2), round(ap_dec, 2)]

OUT.mkdir(exist_ok=True)
ar.to_csv(OUT / "accounts_receivable.csv", index=False)
ap.to_csv(OUT / "accounts_payable.csv", index=False)
iv.to_csv(OUT / "inventory_valuation.csv", index=False)
bs.to_csv(OUT / "monthly_balance_sheets.csv", index=False)
oe.to_csv(OUT / "operating_expenses.csv", index=False)
print({n: d.shape for n, d in [("ar", ar), ("ap", ap), ("inv", iv), ("bs", bs), ("opex", oe)]})
