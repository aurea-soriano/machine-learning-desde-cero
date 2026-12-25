"""Ejecuta las celdas Python de estas prácticas y conserva texto y figuras."""
import os
from pathlib import Path
import io
import base64
import contextlib
import nbformat as nb
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from threadpoolctl import threadpool_limits

raiz = Path(__file__).resolve().parent

def ejecutar(archivo):
    libro = nb.read(archivo, as_version=4)
    entorno = {'__name__': '__main__'}
    numero = 0
    for celda in libro.cells:
        if celda.cell_type != 'code':
            continue
        numero += 1
        celda.execution_count = numero
        celda.outputs = []
        salida = io.StringIO()

        def guardar_texto():
            if salida.tell():
                celda.outputs.append(nb.v4.new_output('stream', name='stdout', text=salida.getvalue()))
                salida.seek(0)
                salida.truncate()

        def dibujar():
            guardar_texto()
            for indice in plt.get_fignums():
                imagen = io.BytesIO()
                plt.figure(indice).savefig(imagen, format='png', dpi=105, bbox_inches='tight')
                datos = base64.b64encode(imagen.getvalue()).decode('ascii')
                celda.outputs.append(nb.v4.new_output('display_data', data={'image/png':datos}))
            plt.close('all')

        with contextlib.redirect_stdout(salida), contextlib.redirect_stderr(salida):
            plt.show = dibujar
            exec(compile(celda.source,archivo.name,'exec'),entorno)
            dibujar()
    nb.validate(libro)
    nb.write(libro,archivo)

if __name__=='__main__':
    os.chdir(raiz)
    with threadpool_limits(1):
        for archivo in sorted((raiz/'notebooks').glob('*.ipynb')):
            print(archivo.name,flush=True)
            ejecutar(archivo)
