import csv
import os
import re
from pathlib import Path

root = Path(__file__).resolve().parent
output_csv = root / 'all_files_analysis.csv'

allowed_exts = {'.html', '.css', '.js', '.ps1'}


def clean_text(text: str) -> str:
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    return text


def extract_title(text: str) -> str:
    m = re.search(r'<title[^>]*>(.*?)</title>', text, re.I | re.S)
    return re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else ''


def count_pattern(text: str, pattern: str) -> int:
    return len(re.findall(pattern, text, flags=re.I | re.S))

rows = []
for path in sorted(root.iterdir()):
    if path.is_file() and path.suffix.lower() in allowed_exts:
        text = clean_text(path.read_text(encoding='utf-8', errors='ignore'))
        lines = text.count('\n') + (1 if text else 0)
        words = len(re.findall(r'\b\w+\b', text))
        chars = len(text)

        title = extract_title(text) if path.suffix.lower() == '.html' else ''
        headings = len(re.findall(r'<h[1-6][^>]*>(.*?)</h[1-6]>', text, flags=re.I | re.S))
        links = count_pattern(text, r'<a\b[^>]*href=')
        buttons = count_pattern(text, r'<button\b')
        inputs = count_pattern(text, r'<input\b')
        forms = count_pattern(text, r'<form\b')
        scripts = count_pattern(text, r'<script\b')
        styles = count_pattern(text, r'<style\b')
        functions = count_pattern(text, r'function\s+[A-Za-z0-9_]+') if path.suffix.lower() == '.js' else 0

        preview = ' '.join(text.split())[:500]
        rows.append({
            'file_name': path.name,
            'type': path.suffix.lower().replace('.', ''),
            'lines': lines,
            'words': words,
            'characters': chars,
            'title': title,
            'headings': headings,
            'links': links,
            'buttons': buttons,
            'inputs': inputs,
            'forms': forms,
            'script_tags': scripts,
            'style_tags': styles,
            'functions': functions,
            'preview': preview,
            'full_text': text,
        })

fieldnames = [
    'file_name', 'type', 'lines', 'words', 'characters', 'title', 'headings',
    'links', 'buttons', 'inputs', 'forms', 'script_tags', 'style_tags', 'functions',
    'preview', 'full_text'
]

with output_csv.open('w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
    writer.writeheader()
    writer.writerows(rows)

print(f'Wrote {len(rows)} rows to {output_csv}')
