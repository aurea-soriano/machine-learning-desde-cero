# Proyecto integrador · Reconocimiento de dígitos

Un archivo quiere clasificar imágenes de dígitos manuscritos y derivar a revisión humana los casos dudosos. Investiga si el modelo puede reducir los errores al aceptar automáticamente solo una parte de las imágenes.

```python
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
X, y = load_digits(return_X_y=True)
Xt, Xp, yt, yp = train_test_split(X, y, stratify=y, test_size=.2, random_state=17)
```

1. Dibuja una muestra de entrenamiento con `plt.imshow(Xt[0].reshape(8,8), cmap="gray")`. Describe qué representa cada columna. Investiga si la partición permite afirmar que se generaliza a nuevos escritores.
2. Compara una referencia constante, regresión logística, k-NN y un bosque. Usa los mismos cinco pliegues estratificados. Ajusta cada transformación dentro del pipeline. Registra la media y la desviación de F1 macro.
3. Elige una familia. Con predicciones fuera de pliegue usa la probabilidad máxima como indicador de confianza. Ensaya umbrales de 0,5 a 0,95. Calcula cobertura como fracción aceptada y riesgo como fracción de errores entre los aceptados. Si nadie es aceptado, el riesgo queda indefinido.
4. Elige en validación el umbral con menor riesgo entre los que cubran al menos el 80 %. Si ninguno cumple, informa la limitación. La puntuación máxima puede estar mal calibrada.
5. Congela las decisiones, reentrena y evalúa una vez en prueba. Informa cobertura, riesgo, F1 macro sin rechazo, matriz de confusión y cobertura por dígito. Muestra tres errores si existen. Indica qué no puedes concluir sobre fotos de teléfonos.
6. Guarda y recupera el pipeline y el umbral. Verifica que las decisiones coincidan. Propón una señal de monitoreo y una acción ante un aumento de rechazos.

## Entrega y evaluación

Entrega un notebook reproducible y una ficha de una página con el uso previsto, los datos, las métricas, los errores, las limitaciones y una recomendación. Se asignan 5 puntos por diseño sin fugas, 5 por comparación justa, 5 por análisis de riesgo y 5 por reproducibilidad y comunicación.
