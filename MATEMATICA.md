# Fundamentos matemáticos

Una fila x contiene d atributos. La matriz X reúne n filas y el vector y contiene las respuestas. Una función f transforma x en una predicción. El residuo es y − f(x). El entrenamiento busca parámetros que reduzcan una pérdida promedio. La validación estima el desempeño para elegir una configuración.

## Escala y distancia

Estandarizar sustituye xⱼ por (xⱼ − μⱼ)/σⱼ, con parámetros calculados solo en el entrenamiento de cada pliegue. Si la desviación es cero, se puede retirar la columna. En distancia euclidiana, cambiar metros por centímetros multiplica por 10 000 el término cuadrático de esa variable. Esto explica el experimento de la práctica 05.

## Regresión y regularización

| Método | Criterio o regla | Interpretación |
|---|---|---|
| Referencia | La mediana minimiza Σᵢ abs(yᵢ − c). La media minimiza Σᵢ(yᵢ − c)² | Una referencia debe corresponder a la métrica elegida. |
| Mínimos cuadrados | Minimizar ‖y − Xw‖². El gradiente nulo da XᵀXw = Xᵀy | Se puede resolver con SVD sin invertir explícitamente la matriz. |
| Ridge | Añade λ‖w‖² a la suma de cuadrados | El sistema incorpora λI y reduce sensibilidad a colinealidad. |
| Lasso | Añade λΣⱼ abs(wⱼ) al promedio de cuadrados dividido por dos | El vértice de la penalización en cero permite coeficientes exactamente nulos. |
| Elastic Net | Penaliza con λ[ρ‖w‖₁ + (1−ρ)‖w‖²/2] | ρ controla la mezcla entre Lasso y Ridge. |
| Huber | Para u = abs(residuo), usa u²/2 hasta δ y δ(u−δ/2) después | La derivada queda acotada. Un punto extremo en x aún puede influir mucho. |
| SVR | Minimiza ‖w‖²/2 + CΣᵢ max(0,abs(yᵢ−fᵢ)−ε) | El tubo de radio ε ignora desviaciones pequeñas. |

Las fórmulas explican los objetivos. Las convenciones de normalización de λ y el tratamiento de la escala residual varían entre implementaciones. El intercepto se suele dejar sin penalización.

## Clasificación y proximidad

| Método | Regla | Consecuencia |
|---|---|---|
| Referencia mayoritaria | argmaxₖ nₖ | Puede lograr exactitud alta y omitir clases pequeñas. |
| Logística | p = σ(wᵀx + b). Para varias clases, pₖ = exp(zₖ)/Σⱼexp(zⱼ) | Se minimiza la entropía cruzada −Σᵢ log pᵢ de las clases verdaderas. |
| k-NN | Promedio local de y o proporción de vecinos por clase | k pequeño conserva detalles y aumenta sensibilidad al ruido. |
| Naive Bayes gaussiano | Elegir el máximo de log πₖ + Σⱼ log N(xⱼ; μₖⱼ,σ²ₖⱼ) | El producto de densidades supone independencia condicional dada la clase. |
| SVM | Con y ∈ {−1,1}, minimizar ‖w‖²/2 + CΣᵢ max(0,1−yᵢfᵢ) | Un kernel radial exp(−γ‖x−x′‖²) reduce la influencia de puntos lejanos. |

## Árboles y ensambles

En cada división se maximiza la impureza del nodo padre menos el promedio ponderado de las impurezas hijas. Para clasificación, Gini vale 1 − Σₖpₖ². Para regresión cuadrática, se usa la varianza dentro del nodo y se predice su media.

- **Random Forest.** Promedia B predicciones o distribuciones de clase. Si los árboles tienen varianza σ² y correlación común ρ, la varianza del promedio es σ²[ρ+(1−ρ)/B]. La selección aleatoria de atributos busca reducir esa correlación.
- **Gradient Boosting.** Actualiza Fₘ = Fₘ₋₁ + ηhₘ. El nuevo árbol aproxima el gradiente negativo de la pérdida. Para la mitad del error cuadrático, este objetivo es y − Fₘ₋₁.
- **XGBoost.** Para una hoja con sumas G y H de primeras y segundas derivadas, minimizar Gw + (H+λ)w²/2 da w = −G/(H+λ), en la versión con penalización L2.
- **LightGBM.** Estima ganancias sobre histogramas. Elige la hoja con mayor ganancia disponible. Limitar hojas y tamaño mínimo controla el crecimiento de ramas profundas.
- **CatBoost.** En un esquema ordenado, una categoría puede codificarse mediante (suma previa de objetivos + a·prior)/(conteo previo + a). Se excluye el objetivo de la propia fila. En la práctica 16 los atributos son numéricos.

## Aprendizaje no supervisado

- **PCA.** Para X centrada, X = UΣVᵀ. Las primeras k columnas de V maximizan varianza proyectada. La proporción retenida es Σᵢ₌₁ᵏ σᵢ² / Σⱼ σⱼ².
- **K-means.** Minimiza Σᵢ‖xᵢ−μ asignada‖². Fijar los centros y reasignar puntos reduce o conserva el costo. Recalcular las medias también. Puede converger a óptimos locales.
- **Aglomerativo.** El enlace simple fusiona los grupos con menor distancia entre cualquier par de puntos. Un puente de pocos puntos puede unir dos nubes.
- **DBSCAN.** Un núcleo contiene al menos min_samples observaciones en su vecindad de radio ε, contando el propio punto. La expansión entre núcleos forma grupos y admite puntos de borde y ruido.

## Evaluación e interpretación

MAE es la media del valor absoluto de los residuos. RMSE es la raíz de su cuadrado medio. MAPE promedia errores absolutos relativos y requiere objetivos distintos de cero. F1 = 2VP/(2VP + FP + FN). F1 macro promedia por clase. La silueta (b−a)/max(a,b) compara distancia media interna a con la menor distancia media a otro grupo b. ARI ajusta la concordancia entre particiones por la esperada al azar.

La importancia por permutación mide la caída de la métrica al desordenar una columna. SHAP promedia aportes marginales en coaliciones de variables con ponderación de Shapley. El valor base más los aportes reconstruye la salida explicada. LIME minimiza un error local ponderado por proximidad más una penalización de complejidad. La fidelidad depende del entorno perturbado.

**Ejercicio resuelto.** Con 8 verdaderos positivos, 2 falsos positivos y 6 falsos negativos, la precisión es 8/10, la sensibilidad 8/14 y F1 vale 16/24 ≈ 0,667. Si omitir un caso cuesta ocho veces más que una falsa alarma, el costo de estos errores asciende a 50 unidades.
