import csv
from pathlib import Path
from fpdf import FPDF

root = Path(__file__).resolve().parent
csv_path = root / 'all_files_analysis.csv'
pdf_path = root / 'all_files_analysis.pdf'

pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()
pdf.set_font('Helvetica', 'B', 12)
pdf.cell(0, 10, 'Blood Donation System File Analysis', ln=True)
pdf.set_font('Helvetica', '', 8)

with csv_path.open('r', encoding='utf-8', newline='') as f:
    reader = csv.reader(f)
    headers = next(reader)
    for idx, row in enumerate(reader, start=2):
        if idx % 30 == 2:
            pdf.add_page()
            pdf.set_font('Helvetica', 'B', 10)
            pdf.cell(0, 8, 'File analysis continued', ln=True)
            pdf.set_font('Helvetica', '', 8)
        pdf.set_font('Helvetica', 'B', 8)
        pdf.cell(0, 6, f"{idx-1}. {row[0]}", ln=True)
        pdf.set_font('Helvetica', '', 8)
        for h, v in zip(headers[1:], row[1:]):
            text = f"{h}: {v}"
            if len(text) > 150:
                text = text[:147] + '...'
            pdf.multi_cell(0, 5, text)
        pdf.ln(1)

pdf.output(str(pdf_path))
print(f'Created PDF: {pdf_path}')
