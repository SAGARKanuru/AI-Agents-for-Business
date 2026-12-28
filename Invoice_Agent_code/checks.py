# AI Agents for Business, episode 3: plain Python checks + an Excel file (no AI, no API key needed)
import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

VENDORS = json.load(open("vendors.json"))
APPROVAL_LIMIT = 2000

def check(inv: dict, seen: set) -> list[str]:
    flags = []
    for item in inv["line_items"]:
        if abs(item["quantity"] * item["unit_price"] - item["amount"]) > 0.01:
            flags.append(f"wrong line amount: {item['description']}")
    lines = round(sum(item["amount"] for item in inv["line_items"]), 2)
    if abs(lines - inv["subtotal"]) > 0.01:
        flags.append(f"lines add up to {lines:,.2f}, not {inv['subtotal']:,.2f}")
    if abs(inv["subtotal"] + inv["tax"] - inv["total"]) > 0.01:
        flags.append("subtotal plus tax is not the total")
    key = (inv["vendor"], inv["invoice_number"])
    if key in seen:
        flags.append("duplicate invoice")
    seen.add(key)
    vendor = VENDORS.get(inv["vendor"])
    if vendor is None:
        flags.append("unknown vendor")
    elif inv["bank_account_last4"] != vendor["bank_last4"]:
        flags.append("bank account changed: call the vendor")
    return flags

invoices = json.load(open("extracted.json"))
seen = set()
for inv in invoices:
    inv["flags"] = check(inv, seen)
    if inv["flags"]:
        inv["status"] = "flagged"
    elif inv["total"] > APPROVAL_LIMIT:
        inv["status"] = "needs approval"
    else:
        inv["status"] = "ready to pay"
json.dump(invoices, open("checked.json", "w"), indent=2)

wb = Workbook()
ws = wb.active
ws.title = "Invoices"
ws.append(["File", "Vendor", "Invoice", "Due", "Total", "Status", "Flags"])
for cell in ws[1]:
    cell.font = Font(bold=True)
red = PatternFill("solid", fgColor="FDE2E2")
for inv in invoices:
    ws.append([inv["file"], inv["vendor"], inv["invoice_number"], inv["due_date"],
               inv["total"], inv["status"], "; ".join(inv["flags"])])
    ws.cell(ws.max_row, 5).number_format = "$#,##0.00"
    if inv["flags"]:
        for cell in ws[ws.max_row]:
            cell.fill = red
wb.save("invoices.xlsx")

for inv in invoices:
    print(f"{inv['status']:<15} {inv['invoice_number']:<8} {inv['total']:>9,.2f}  {'; '.join(inv['flags'])}")
