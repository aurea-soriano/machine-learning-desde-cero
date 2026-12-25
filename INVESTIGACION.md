# Laboratorio de investigación reproducible

## Estudio A · Vecindad y escala

Hipótesis previa. El escalado mejora más a k-NN que al árbol en Wine. Reserva 25 % con semilla 42. En el resto compara dos modelos con y sin estandarización. Usa 5 pliegues estratificados idénticos por réplica y 10 semillas. Para cada semilla calcula la diferencia de F1 macro con y sin escala para cada algoritmo. Grafica la diferencia entre esas dos mejoras. Las mismas filas se reutilizan entre réplicas, así que presenta dispersión descriptiva. Congela el método antes de evaluar la reserva.

## Estudio B · Crecimiento intercensal

Reproduce la práctica 18 y contrasta la elección por MAE con la elección por MAPE. Calcula también WAPE = suma de errores absolutos / suma de población observada. Explica por qué WAPE y MAE siempre inducen el mismo orden sobre el mismo conjunto positivo. Repite excluyendo Lima del ajuste y la evaluación. Distingue esta prueba de sensibilidad de una segunda evaluación temporal independiente.

## Estudio C · Explicaciones estables

Mantén fijos bosque, muestra y datos de referencia en la práctica 17. Para 20 semillas y tres tamaños de muestra de LIME, registra fidelidad local y las tres variables con mayor peso absoluto. Compara conjuntos por Jaccard, tamaño de intersección dividido por tamaño de unión. Repite con una variable duplicada y vuelve a entrenar. Discute cómo la redundancia altera el reparto de importancia.

## Registro para cada entrega

| Campo | Contenido verificable |
|---|---|
| Pregunta | Hipótesis previa y resultado que la refutaría |
| Datos | Fuente, unidades, exclusiones, fecha de corte, sujetos repetidos |
| Protocolo | Particiones, semillas, transformaciones, métrica y presupuesto |
| Entorno | Commit de Git, plataforma, versión de Python y dependencias |
| Evidencia | Tabla por réplica, figura con unidades y comparación de referencia |
| Límites | Fugas potenciales, incertidumbre, sesgos, población de aplicación |
| Reproducción | Comando, tiempo, resultado esperado y tolerancia numérica |

Para documentar el entorno usa `python -m pip freeze > entorno.txt`, `python -VV` y `git rev-parse HEAD` en una copia clonada. Conserva las particiones y salidas de cada experimento. Evita registrar datos personales en artefactos públicos.
