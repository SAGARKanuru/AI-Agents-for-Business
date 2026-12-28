# AI Agents for Business, episode 3: extract every invoice PDF with structured output
import json, os
from pathlib import Path
from pypdf import PdfReader
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

llm = init_chat_model(os.environ["MODEL"], model_provider="openai", temperature=0)

class LineItem(BaseModel):
    description: str
    quantity: float
    unit_price: float
    amount: float

class Invoice(BaseModel):
    vendor: str
    invoice_number: str
    invoice_date: str = Field(description="YYYY-MM-DD")
    due_date: str = Field(description="YYYY-MM-DD")
    line_items: list[LineItem]
    subtotal: float
    tax: float
    total: float
    bank_account_last4: str = Field(description="last 4 digits of the account to pay")

extractor = llm.with_structured_output(Invoice)

PROMPT = """Extract this supplier invoice exactly as written.
Copy every number as printed. Do not fix or recalculate anything.

{text}"""

files = sorted(Path("invoices").glob("*.pdf"))
texts = ["\n".join(page.extract_text() for page in PdfReader(f).pages) for f in files]
results = extractor.batch([PROMPT.format(text=t) for t in texts],
                          config={"max_concurrency": 4})

invoices = []
for file, invoice in zip(files, results):
    invoices.append({"file": file.name, **invoice.model_dump()})
    print(f"{file.name:<27} {invoice.vendor:<23} {invoice.invoice_number:<8} {invoice.total:>9,.2f}")

json.dump(invoices, open("extracted.json", "w"), indent=2)
