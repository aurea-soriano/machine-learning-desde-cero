# Machine Learning clásico en español

[Libro interactivo](index.html) · [Matemática](MATEMATICA.md) · [Experimentos](INVESTIGACION.md) · [Proyecto final](PROYECTO.md)

Descarga el proyecto y abre el archivo index.html en tu navegador. El libro funciona sin conexión e incluye resultados, figuras, búsqueda y un simulador de decisiones. GitHub muestra el código fuente del HTML si lo abres en la vista de archivos.

**¿Qué cambia cuando modificas un solo dato?** En la práctica 03 moverás el punto rojo y medirás cuánto cambia la pendiente de dos regresores.

![Respuesta de mínimos cuadrados y Huber ante un valor atípico](figuras/03_atipicos.png)

21 prácticas en Python con datos de scikit-learn, simulaciones y censos del INEI. Basta una CPU. Si estás empezando, abre la práctica 00. Si ya entrenas modelos, intenta explicar el resultado de la 05 antes de ejecutar el código.

## Primeros pasos

Instala Python 3.12 y abre una terminal en la carpeta del proyecto. Crea el entorno con `python -m venv .venv`. Actívalo con `source .venv/bin/activate` en macOS o Linux, o con `.venv\Scripts\Activate.ps1` en PowerShell.

```bash
python -m pip install -r requirements.txt
python -m jupyterlab
```

Abre la carpeta notebooks en JupyterLab. Avanza con Mayús + Enter. Antes de modificar una celda, anota qué esperas observar. Reinicia el kernel y ejecuta todo para comprobar tu respuesta.

## Ruta de aprendizaje

| Práctica | Pregunta de trabajo |
|---|---|
| [00 · De una pregunta a una predicción](notebooks/00_inicio.ipynb) | Una sola observación ofrece poca evidencia. ¿Qué cambiaría si el último lote tuviera 600 páginas? |
| [01 · Explorar sin contaminar la prueba](notebooks/01_exploracion.ipynb) | ¿Qué clases se solapan? Prueba otra pareja de variables usando solo entrenamiento. |
| [02 · Preparar datos mixtos](notebooks/02_preparacion.ipynb) | ¿Cómo detectarías que están llegando muchas rutas desconocidas? |
| [03 · Una observación cambia la recta](notebooks/03_atipicos.ipynb) | Mueve el punto al centro de la nube en x. ¿Qué ocurre con la pendiente y el intercepto? |
| [04 · Comparar regresores](notebooks/04_regresion.ipynb) | ¿El ganador supera a la mediana en cada pliegue? Explica por qué RMSE da más peso a errores grandes. |
| [05 · Clasificar tres cultivares](notebooks/05_clasificacion.ipynb) | ¿En cuántos pliegues mejora k-NN al escalar? Identifica la variable que más podría dominar la distancia. |
| [06 · Elegir y explicar un modelo](notebooks/06_seleccion.ipynb) | Si cambias el modelo después de ver estos errores, ¿qué nueva evidencia necesitarás para evaluarlo? |
| [07 · Decidir con probabilidades](notebooks/07_umbral.ipynb) | ¿Qué umbral elegirías si cada omisión costara el doble? Usa solo validación para decidir. |
| [08 · Proyectar datos de alta dimensión](notebooks/08_pca.ipynb) | ¿Por qué explicar más varianza podría dar una visualización menos útil para distinguir cultivares? |
| [09 · Descubrir grupos sin etiquetas](notebooks/09_clustering.ipynb) | La silueta usa distancias y excluimos el ruido. El índice de Rand ajustado (ARI) compara todas las asignaciones con la verdad simulada, incluyendo el ruido como otra etiqueta. ¿Por qué discrepan? |
| [10 · Guardar y usar el modelo](notebooks/10_inferencia.ipynb) | ¿Qué registrarías para detectar cambios en las mediciones y en la calidad de las predicciones? |
| [11 · Regresión lineal desde cero](notebooks/11_gradiente.ipynb) | Multiplica x por diez. ¿Cómo cambia la tasa máxima estable? |
| [12 · Regresión logística con NumPy](notebooks/12_logistica.ipynb) | ¿Por qué comparar probabilidades aporta más información que comparar solo las etiquetas? |
| [13 · Fronteras de decisión y k-NN desde cero](notebooks/13_fronteras.ipynb) | ¿Qué modelos crean pequeñas islas alrededor de observaciones aisladas? |
| [14 · Separar sesgo, varianza y ruido](notebooks/14_sesgo_varianza.ipynb) | Duplica el ruido y repite el experimento. ¿Se mantiene el grado con menor error esperado? |
| [15 · PCA y K-means con NumPy](notebooks/15_pca_kmeans.ipynb) | Repite con diez inicializaciones. ¿Menor inercia implica mayor concordancia con los cultivares? |
| [16 · Comparar XGBoost, LightGBM y CatBoost](notebooks/16_boosting.ipynb) | ¿Se mantiene el orden si igualas el tiempo de entrenamiento en lugar del número de rondas? |
| [17 · Explicar una predicción con SHAP y LIME](notebooks/17_explicabilidad.ipynb) | ¿Qué variables aparecen en ambos métodos? Explica por qué una asociación predictiva no prueba causalidad. |
| [18 · Perú · reconstruir el censo de 2017](notebooks/18_peru_pronostico.ipynb) | Una sola transición limita la generalización. ¿Qué cambia si ponderas cada territorio por su población? |
| [19 · Perú · trayectorias intercensales](notebooks/19_peru_grupos.ipynb) | ¿La partición es estable al excluir un territorio extremo? Compara solo los territorios comunes. |
| [20 · Reproducibilidad y validación por grupos](notebooks/20_investigacion.ipynb) | Diseña una ablación variando el ruido individual. ¿Cuándo deja de funcionar la memorización? |

## Tres resultados para discutir

- **Escala.** En Wine, k-NN obtuvo un F1 macro medio de 0,659 sin estandarizar y 0,958 al estandarizar dentro de cinco pliegues. El cambio se debe al modo de calcular las distancias en este experimento. ¿Qué ocurre con un árbol?
- **Complejidad.** Entre los diez candidatos de regresión, incluida la referencia, la regresión lineal obtuvo el menor MAE medio en validación. Su MAE de prueba fue 42,79. Cambia el tamaño del entrenamiento y vuelve a comparar solo en validación.
- **Geometría.** En las dos lunas, compara la separación visual con la silueta y el índice de Rand ajustado. ¿Qué criterio usarías si desconocieras las etiquetas?

![Tres agrupamientos de dos lunas](figuras/09_clustering.png)

## Para profundizar

Consulta la [galería de figuras](figuras/) y desarrolla el [proyecto integrador](PROYECTO.md). Para conocer la descripción y procedencia de las bases usa `print(load_wine().DESCR)` o `print(load_diabetes().DESCR)` tras importar la función correspondiente desde sklearn.datasets. Los ejemplos clínicos son ejercicios estadísticos.

Ejecuta `python verificar.py` desde la raíz para comprobar el código de las prácticas sin abrir Jupyter. GitHub Actions ejecuta esa misma comprobación en cada push y pull request.


## Galería animada

| Descenso de gradiente | Frontera de k-NN | Centros de K-means |
|---|---|---|
| ![Gradiente](figuras/gradiente.gif) | ![Frontera](figuras/frontera.gif) | ![K-means](figuras/centroides.gif) |

## Reproducción

Usa Python 3.12. La versión probada utiliza Linux x86-64 en CPU. Para las prácticas peruanas mantén la carpeta [datos](datos/README.md) junto a notebooks. En las prácticas 16 y 17 se usan bibliotecas adicionales incluidas en requirements.txt. Si instalas en macOS, LightGBM puede requerir OpenMP.

- `python verificar.py` ejecuta las celdas de código sin reescribir los notebooks.
- `python ejecutar.py` actualiza las salidas de texto y las figuras de estas prácticas usando Python. El ejecutor admite código Python estándar y gráficos con plt.show().
- `python animar.py` regenera los GIF.
- `python libro.py` reconstruye la edición HTML desde los cuadernos ejecutados, los GIF y las guías.

El proyecto mantiene separado el estudio exploratorio de la evaluación. Una vez consultada la prueba, si retocas el método necesitas otra evaluación independiente. Cuando compares varios cuadernos que reutilizan Wine, recuerda que la reserva de datos se repite.
