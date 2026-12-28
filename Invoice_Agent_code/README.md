# AI Agents for Business, episode 3: Invoice Extraction Agent

Turns a folder of PDF invoices into structured data with an LLM, checks every invoice with plain Python
(line math, duplicates, changed bank accounts, approval limit), and writes an Excel file for the finance team.
All suppliers and invoices are fictional. Tested with langchain 1.7.

```
pip install langchain langchain-openai pypdf openpyxl
export OPENAI_API_KEY="sk-..." MODEL="your-chat-model"
python extract.py    # invoices/*.pdf -> extracted.json
python checks.py     # -> checked.json + invoices.xlsx (flagged rows in red)
python -m http.server 8080   # then open http://localhost:8080/payables.html
```

`make_invoices.py` rebuilds the sample PDFs from `invoice_data.py` (needs `pip install reportlab`).

A changed bank account is flagged, never paid automatically: confirm it by calling the supplier on a phone
number you already have. For scanned paper invoices, run OCR or use a vision model first.
