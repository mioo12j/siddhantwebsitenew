"""Contact sheet: python sheet.py out.jpg cellW cellH columns file [file ...]"""
import sys
from PIL import Image

out, w, h, cols = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
files = sys.argv[5:]
rows = (len(files) + cols - 1) // cols
o = Image.new('RGB', (cols * (w + 8) - 8, rows * (h + 8) - 8), '#222')
for i, f in enumerate(files):
    a = Image.open(f).convert('RGB').resize((w, h), Image.LANCZOS)
    o.paste(a, ((i % cols) * (w + 8), (i // cols) * (h + 8)))
o.save(out, quality=89)
print(o.size, len(files))
