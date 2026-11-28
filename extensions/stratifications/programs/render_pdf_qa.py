#!/usr/bin/env python3
"""Render each final chapter page and make three-page layout sheets."""
from pathlib import Path
import argparse
import hashlib
import json
import fitz
from PIL import Image, ImageDraw

p = argparse.ArgumentParser()
p.add_argument('--output', type=Path, required=True)
a = p.parse_args()
root = Path(__file__).resolve().parents[1]
pdf = root / 'chapter/stratifications.pdf'
a.output.mkdir(parents=True, exist_ok=True)
doc = fitz.open(pdf)
pages = []
for i, page in enumerate(doc):
    dest = a.output / ('page_%02d.png' % (i + 1))
    page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False).save(dest)
    pages.append(str(dest))
sheets = []
for start in range(0, len(pages), 3):
    thumbs = []
    for i in range(start, min(start+3, len(pages))):
        im = Image.open(pages[i]).convert('RGB')
        im.thumbnail((720, 1050))
        thumbs.append((i, im))
    canvas = Image.new('RGB', (3*740, 1110), '#dddddd')
    draw = ImageDraw.Draw(canvas)
    for n, (i, im) in enumerate(thumbs):
        canvas.paste(im, (n*740+10, 35))
        draw.text((n*740+20, 12), 'PDF page %d' % (i+1), fill='black')
    dest = a.output / ('sheet_%02d_%02d.png' % (start+1, min(start+3, len(pages))))
    canvas.save(dest)
    sheets.append(str(dest))
receipt = {'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
           'pages': len(pages), 'page_images': pages, 'sheets': sheets,
           'rendering_only': 'Visual inspection is separately recorded by the reviewer.'}
(root / 'program_outputs/pdf_render_receipt.json').write_text(
    json.dumps(receipt, indent=2)+'\n')
print(json.dumps({'pages':len(pages), 'sheets':sheets}, indent=2))
