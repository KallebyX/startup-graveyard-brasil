"""Valida estrutura e gera representações derivadas; não valida fatos."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
rows = json.loads((root / 'data/startups.json').read_text(encoding='utf-8'))
fields = ['name', 'year', 'sector', 'status', 'reason', 'url', 'sourceName']
seen = set()
for row in rows:
    assert set(row) == set(fields), row
    assert isinstance(row['year'], int) and 1990 <= row['year'] <= 2100, row
    assert all(isinstance(row[k], str) and row[k].strip() for k in fields if k != 'year'), row
    assert row['url'].startswith('https://'), row
    name = row['name'].casefold().strip()
    assert name not in seen, f'Duplicado: {name}'
    seen.add(name)
with (root / 'data/startups.csv').open('w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
(root / 'data.js').write_text('window.GRAVEYARD = ' + json.dumps(rows, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')
print(f'{len(rows)} registros aprovados na validação estrutural.')

# Regenera HTML indexável, sitemap e índice para IA a partir dos mesmos dados.
import seo
