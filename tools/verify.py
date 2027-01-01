"""Read-only checks for the Panto study. Python standard library only."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

root = Path(__file__).resolve().parents[1]
for page in root.rglob('*.md'):
    text = page.read_text(encoding="utf-8")
    for href in re.findall(r'\]\(([^)]+)\)|src="([^"]+)"', text):
        path = (href[0] or href[1]).split('#')[0]
        if path and '://' not in path:
            assert (page.parent / path).exists(), (page, path)
for svg in (root / "assets").glob("*.svg"):
    ET.parse(svg)
print("PASS  Local document links and SVG markup")
model = root / "engineering/Model"
with tempfile.TemporaryDirectory() as tmp:
    script = Path(tmp) / 'estimate.py'
    script.write_bytes((model / script.name).read_bytes())
    subprocess.run([sys.executable, str(script)], check=True)
    for result in ('Scenarios.csv', 'Pixel_budget.csv'):
        assert (Path(tmp) / result).read_bytes() == (model / result).read_bytes(), result
with (model / 'Scenarios.csv').open(encoding='utf-8-sig') as file:
    rows = list(csv.reader(file))[1:]
    assert len(rows) == 12
    for start in (0, 6):
        group = rows[start:start+6]
        average = sum(int(r[2]) * float(r[9]) for r in group[:-1]) / 60
        assert abs(average - float(group[-1][9])) < 0.001
        assert abs(float(group[-1][10]) / average - float(group[-1][11])) < 0.002
print("PASS  Scenario reproduction and weighted averages")
hashes = {}
archives = list((root / 'archive').glob('*.zip'))
assert len(archives) == 5
for path in archives:
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None, path
        if path.name.startswith('H7-'):
            for name in z.namelist():
                assert name not in hashes
                if name == 'H7/SHA256SUMS.txt':
                    manifest = z.read(name).decode().splitlines()
                else:
                    hashes[name] = hashlib.sha256(z.read(name)).hexdigest()
expected = {'H7/' + line[66:]: line[:64] for line in manifest}
assert expected == hashes
print("PASS  Five archives and all H7 checksums")
