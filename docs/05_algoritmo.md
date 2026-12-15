<!-- Dueño: Integrante 5.
CONTRATO:
- [x] Diagrama de flujo limpio (entrenamiento | inferencia).
- [x] Pseudocódigo corto: ConstruirMatriz(corpus) y PredecirSiguientePalabra(palabra_actual, k).
- [x] Generación por muestreo (ruleta).
- [x] Explicación línea por línea.
- [x] Complejidad básica (O(N) entrenamiento, Top-k, generación).
CÓDIGO: src/markov_nlp/algoritmo.py (los nombres del pseudocódigo corresponden 1 a 1).
Imágenes: docs/img/05-*.png
-->
# 5. Diseño del algoritmo

## 5.1 Diagrama de flujo

La solución tiene dos fases: el **entrenamiento**, que recorre el corpus una sola vez y construye la matriz de transición $P$, y la **inferencia**, que consulta $P$ cada vez que el usuario escribe una palabra.

![Diagrama de flujo: entrenamiento e inferencia](img/05-diagrama-flujo.png)

## 5.2 Fase 1: ConstruirMatriz(corpus)

```text
 1  función ConstruirMatriz(corpus, laplace)
 2      C ← tabla hash vacía de contadores;  W ← ∅
 3      para cada oración o en corpus:
 4          t ← Tokenizar(o)                      # [<s>, w1, ..., wn, </s>]
 5          si |t| = 2: continuar                 # oración vacía
 6          para i ← 1 hasta |t| − 1:
 7              C[t[i−1]][t[i]] ← C[t[i−1]][t[i]] + 1
 8          W ← W ∪ {t[1], ..., t[|t|−2]}
 9      si W = ∅: error "el corpus no tiene palabras"
10      V ← Ordenar(W) + [</s>];   K ← [<s>] + Ordenar(W)
11      para cada a en K:
12          C(a) ← Σ_b C[a][b]
13          para cada b en V:
14              P[a][b] ← (C[a][b] + 1) / (C(a) + |V|)   si laplace
15                        C[a][b] / C(a)                 si no
16      devolver V, K, C, C(a), P
```

Código: `algoritmo.construir_matriz(corpus, laplace=True)`.

## 5.3 Fase 2: PredecirSiguientePalabra(palabra_actual, k)

```text
 1  función PredecirSiguientePalabra(P, palabra_actual, k)
 2      a ← Normalizar(palabra_actual)            # "El" → "el"
 3      si k < 1 o a ∉ K: error
 4      L ← [(b, P[a][b]) para b en V si b ≠ </s> y P[a][b] > 0]
 5      ordenar L por P descendente y, en empate, alfabéticamente
 6      devolver los primeros min(k, |L|) elementos de L
```

Código: `algoritmo.predecir_siguiente_palabra(modelo, palabra_actual, k=3)`.

## 5.4 Generación de texto por muestreo

```text
 1  función GenerarFrase(P, max_palabras)
 2      F ← [<s>]
 3      mientras |F| − 1 < max_palabras:
 4          u ← número uniforme en [0, 1);  acum ← 0
 5          para cada b en V (en su orden):        # ruleta
 6              acum ← acum + P[F.último][b]
 7              si acum > u: salir
 8          añadir b a F
 9          si b = </s>: salir
10      devolver F
```

Código: `algoritmo.muestrear_siguiente_palabra(modelo, palabra, u)` (líneas 4 a 7) y `algoritmo.generar_frase(modelo, aleatorios=None, semilla=None, max_palabras=20)`.

## 5.5 Explicación línea por línea

**ConstruirMatriz.**

- Línea 2: la tabla hash guarda solo los pares que aparecen (representación dispersa); `W` reúne las palabras distintas.
- Líneas 3 a 5: cada oración se normaliza, se tokeniza y se delimita con `<s>` y `</s>`. Si queda vacía se ignora.
- Líneas 6 y 7: se recorre cada par de tokens consecutivos y se incrementa su conteo $C(a,b)$, el numerador de la probabilidad.
- Línea 9: sin palabras no hay modelo (`ValueError`).
- Línea 10: se fija el orden de columnas ($V$, alfabético con `</s>` al final) y de filas ($K$, con `<s>` al inicio).
- Línea 12: $C(a)$ es la suma de la fila, el denominador.
- Líneas 13 a 15: cada celda se calcula con Laplace o con MLE. Cada fila suma 1 por construcción.

**PredecirSiguientePalabra.**

- Línea 2: «El» y «el» son el mismo estado.
- Línea 3: con vocabulario cerrado, una palabra que nunca fue contexto da error en lugar de una predicción inventada.
- Línea 4: se toma la fila de la palabra actual y se descartan `</s>` (un teclado no sugiere «fin de oración») y las probabilidades nulas.
- Líneas 5 y 6: se ordena y se devuelven las $k$ mejores. Con Laplace el orden de los candidatos observados no cambia, porque a toda la fila se le suma la misma constante.

**GenerarFrase.**

- Línea 4: se sortea $u \sim U[0,1)$.
- Líneas 5 a 7: el intervalo $[0,1)$ queda dividido en tramos de longitud $P(b \mid a)$ en el orden de $V$, y se elige el tramo donde cae $u$ (transformada inversa). Así una palabra con el doble de probabilidad sale el doble de veces.
- Líneas 8 y 9: la palabra elegida pasa a ser el nuevo estado; se termina en `</s>` o al llegar a `max_palabras`.
- Con una lista fija de $u$ (parámetro `aleatorios`) la generación es reproducible y se puede verificar a mano.

## 5.6 Complejidad

Sean $N$ el número de tokens del corpus, $B$ el número de bigramas distintos, $d_a$ el número de sucesores de $a$ y $L$ la longitud generada (operaciones en tabla hash $O(1)$ en promedio).

| Operación | Tiempo | Espacio |
|---|---|---|
| Conteo de bigramas (líneas 2–8) | $O(N)$ | $O(\lvert V\rvert + B)$ |
| Ordenar el vocabulario (línea 10) | $O(\lvert V\rvert \log \lvert V\rvert)$ | $O(\lvert V\rvert)$ |
| Matriz densa (líneas 11–15) | $O(\lvert V\rvert^2)$ | $O(\lvert V\rvert^2)$ |
| Top-k ordenando la fila | $O(\lvert V\rvert \log \lvert V\rvert)$ | $O(\lvert V\rvert)$ |
| Top-k con montículo y filas dispersas | $O(d_a \log k)$ | $O(k)$ |
| Generar una oración de $L$ palabras | $O(L\,\lvert V\rvert)$ | $O(L)$ |

El conteo es lineal en el corpus. La matriz densa es cómoda para el ejemplo, pero con $\lvert V\rvert = 50\,000$ tendría $2{,}5 \times 10^9$ celdas (unos 10 GB), por lo que en sistemas reales se guardan solo los pares observados y la probabilidad se calcula al consultarla.

<!-- REF: Jurafsky, D., & Martin, J. H. (2025). Speech and Language Processing (3.ª ed., borrador). Cap. 3: N-gram Language Models.
REF: Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). Introduction to Algorithms (4.ª ed.). MIT Press. -->
