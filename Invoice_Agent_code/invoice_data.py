# Fictional supplier invoices for AI Agents for Business, episode 3.
VENDORS_INFO = {
 "Andes Green Coffee Co.": dict(addr="Calle 12 #4-30, Neiva", phone="+57 8 555 0142", bank="Banco Andino", last4="4471"),
 "BoxCraft Packaging": dict(addr="88 Mill Lane, Springfield", phone="(555) 010-2208", bank="First Harbor Bank", last4="2208"),
 "TrackFast Logistics": dict(addr="1 Depot Way, Springfield", phone="(555) 010-7735", bank="Union Trust", last4="7735"),
 "Roastworks Machinery": dict(addr="410 Foundry St, Riverton", phone="(555) 010-6610", bank="Riverton Savings", last4="6610"),
}
INVOICES = [
 dict(file="andes_inv2041.pdf", vendor="Andes Green Coffee Co.", number="INV-2041", date="2026-12-14", due="2027-01-13",
      lines=[("Green coffee, Colombia Huila", 300, 6.80, 2040.00), ("Freight to Springfield", 1, 120.00, 120.00)],
      subtotal=2160.00, tax_label="Tax (0%)", tax=0.00, total=2160.00, bank_last4="4471", note=""),
 dict(file="andes_inv2041_reminder.pdf", vendor="Andes Green Coffee Co.", number="INV-2041", date="2026-12-14", due="2027-01-13",
      lines=[("Green coffee, Colombia Huila", 300, 6.80, 2040.00), ("Freight to Springfield", 1, 120.00, 120.00)],
      subtotal=2160.00, tax_label="Tax (0%)", tax=0.00, total=2160.00, bank_last4="4471", note="Friendly reminder: this invoice is due on January 13."),
 dict(file="boxcraft_bx1107.pdf", vendor="BoxCraft Packaging", number="BX-1107", date="2026-12-22", due="2027-01-21",
      lines=[("Kraft coffee bags, 250 g", 1000, 0.30, 300.00), ("Gift boxes", 200, 3.75, 750.00)],
      subtotal=1150.00, tax_label="Tax (8%)", tax=92.00, total=1242.00, bank_last4="2208", note=""),
 dict(file="boxcraft_pk889.pdf", vendor="BoxCraft Packaging", number="PK-889", date="2026-12-16", due="2027-01-15",
      lines=[("Kraft coffee bags, 1 kg", 2000, 0.42, 840.00), ("Printed labels", 500, 0.10, 50.00)],
      subtotal=890.00, tax_label="Tax (8%)", tax=71.20, total=961.20, bank_last4="2208", note=""),
 dict(file="roastworks_rm3302.pdf", vendor="Roastworks Machinery", number="RM-3302", date="2026-12-23", due="2026-12-30",
      lines=[("Espresso machine service visit", 1, 480.00, 480.00)],
      subtotal=480.00, tax_label="Tax (0%)", tax=0.00, total=480.00, bank_last4="9921",
      note="Please note: our bank details have changed. Pay to the new account ending 9921."),
 dict(file="trackfast_tf5521.pdf", vendor="TrackFast Logistics", number="TF-5521", date="2026-12-20", due="2027-01-04",
      lines=[("December parcel shipping", 1, 1284.50, 1284.50)],
      subtotal=1284.50, tax_label="Tax (0%)", tax=0.00, total=1284.50, bank_last4="7735", note=""),
]
