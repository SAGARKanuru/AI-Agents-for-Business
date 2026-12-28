# Builds the fictional invoice PDFs used in episode 3.
import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from invoice_data import INVOICES, VENDORS_INFO
out = sys.argv[1] if len(sys.argv) > 1 else 'invoices'
os.makedirs(out, exist_ok=True)
for inv in INVOICES:
    v = VENDORS_INFO[inv['vendor']]
    c = canvas.Canvas(os.path.join(out, inv['file']), pagesize=A4); W, H = A4
    c.setTitle(f"{inv['vendor']} {inv['number']} (sample)")
    c.setFont('Helvetica-Bold', 18); c.drawString(50, H - 70, inv['vendor'])
    c.setFont('Helvetica', 10); c.drawString(50, H - 88, v['addr']); c.drawString(50, H - 102, v['phone'])
    c.setFont('Helvetica-Bold', 22); c.drawRightString(W - 50, H - 70, 'INVOICE')
    c.setFont('Helvetica', 10)
    for k, (a, b) in enumerate([('Invoice number', inv['number']), ('Invoice date', inv['date']), ('Due date', inv['due'])]):
        c.drawRightString(W - 150, H - 95 - k * 15, a + ':'); c.drawRightString(W - 50, H - 95 - k * 15, b)
    c.setFont('Helvetica-Bold', 10); c.drawString(50, H - 160, 'Bill to')
    c.setFont('Helvetica', 10); c.drawString(50, H - 175, 'Kettle & Crate Coffee'); c.drawString(50, H - 189, '22 Roastery Row, Springfield')
    y = H - 240; c.setFont('Helvetica-Bold', 10)
    for x, t, al in [(50, 'Description', 'l'), (360, 'Qty', 'r'), (450, 'Unit price', 'r'), (W - 50, 'Amount', 'r')]:
        (c.drawString if al == 'l' else c.drawRightString)(x, y, t)
    c.line(50, y - 6, W - 50, y - 6); c.setFont('Helvetica', 10)
    for d, q, u, a in inv['lines']:
        y -= 22; c.drawString(50, y, d); c.drawRightString(360, y, f"{q:,}"); c.drawRightString(450, y, f"{u:,.2f}"); c.drawRightString(W - 50, y, f"{a:,.2f}")
    y -= 30; c.line(330, y + 14, W - 50, y + 14)
    for lab, val, bold in [('Subtotal', inv['subtotal'], False), (inv['tax_label'], inv['tax'], False), ('Total due (USD)', inv['total'], True)]:
        c.setFont('Helvetica-Bold' if bold else 'Helvetica', 11 if bold else 10)
        c.drawRightString(450, y, lab); c.drawRightString(W - 50, y, f"{val:,.2f}"); y -= 18
    y -= 30; c.setFont('Helvetica-Bold', 10); c.drawString(50, y, 'Payment details')
    c.setFont('Helvetica', 10); c.drawString(50, y - 15, f"Bank transfer to account ending {inv['bank_last4']}")
    if inv['note']: c.setFont('Helvetica-Oblique', 10); c.drawString(50, y - 40, inv['note'])
    c.setFont('Helvetica', 8); c.drawString(50, 40, 'Sample invoice for a coding tutorial. All companies are fictional.')
    c.save()
print('made', len(INVOICES), 'invoices in', out)
