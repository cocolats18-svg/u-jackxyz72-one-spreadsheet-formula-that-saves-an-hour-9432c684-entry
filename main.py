import os

TEXT = """Customer totals, no pivot table (Google Sheets)
Paste in D1 (spills the whole report):
=QUERY(A2:B,"select A,sum(B) where A is not null group by A order by sum(B) desc label A 'Customer',sum(B) 'Total'",0)

Example A Customer|B Amount -> result D:E:
Ana|120        Customer|Total
Ben|75         Cleo|200
Ana|30         Ana|150
Cleo|200       Ben|75

When: month-end totals from a 5,000-row sales export. One cell replaces rebuilding a pivot, or a SUMIF per customer plus sorting; open-ended A2:B absorbs new rows, so next month is already done.

Error checklist:
- #REF!: spill blocked; clear cells below/right of D1.
- Same customer twice: "Ana " (trailing space) is a second group; trim A.
- Totals low: text amounts ("$120", left-aligned) are skipped; convert B to real numbers first (VALUE helper).
- Header as a customer: start at A2, keep the trailing 0.
- Blank rows are skipped; a blank amount adds nothing, so check missing amounts before trusting a total.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
