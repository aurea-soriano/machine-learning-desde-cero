"""Comprueba los archivos y resultados usados en el libro."""
from pathlib import Path
import re
import nbformat
from PIL import Image

base = Path(__file__).resolve().parent
libro = (base/'index.html').read_text(encoding='utf-8')
notas = sorted((base/'notebooks').glob('*.ipynb'))
assert len(notas)==21 and libro.count('<article hidden>')==len(notas)+4
for i,p in enumerate(notas):
    assert p.name.startswith(f'{i:02}_')
    nb = nbformat.read(p,as_version=4)
    nbformat.validate(nb)
    for c in nb.cells:
        if c.cell_type=='code':
            assert c.execution_count and all(o.output_type!='error' for o in c.outputs)
for imagen in ['gradiente','centroides','frontera']:
    with Image.open(base/f'figuras/{imagen}.gif') as gif:
        assert gif.n_frames>3
for enlace in re.findall(r'\]\(([^)]+)\)',(base/'README.md').read_text(encoding='utf-8')):
    if not enlace.startswith('http'):
        assert (base/enlace).exists(), enlace
print('21 cuadernos válidos, 25 capítulos, 3 GIF animados y enlaces locales comprobados.')
