"""Ejecuta cada notebook con un espacio de nombres independiente."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from threadpoolctl import threadpool_limits
from sklearn import datasets

raiz = Path(__file__).resolve().parent
archivos = sorted((raiz/'notebooks').glob('*.ipynb'))
assert archivos
with threadpool_limits(limits=1):
    for ruta in archivos:
        print(ruta.name)
        entorno = {'__name__':'__main__'}
        for i, celda in enumerate(json.loads(ruta.read_text(encoding='utf8'))['cells']):
            if celda['cell_type']=='code':
                exec(compile(''.join(celda['source']), f'{ruta.name} celda {i}', 'exec'), entorno)
        plt.close('all')
print('Prácticas completadas',len(archivos))
