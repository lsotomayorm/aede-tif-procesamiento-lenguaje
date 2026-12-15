<!-- Dueño: Integrante 4.
CONTRATO:
- [x] Vocabulario V como espacio de estados (ver README: V incluye </s>, no <s>).
- [x] Tokens <s> y </s> y reglas de tokenización (las de modelo.normalizar / modelo.tokenizar).
- [x] P(wi|wi-1) = C(wi-1,wi) / C(wi-1) por conteo (MLE).
- [x] Suavizado de Laplace: (C(wi-1,wi)+1) / (C(wi-1)+|V|), y por qué evita ceros.
- [x] Supuestos del modelo.
CÓDIGO: src/markov_nlp/modelo.py
Imágenes: docs/img/04-*.png
-->
# 4. Modelamiento matemático (bigramas)

## 4.1 Del texto al espacio de estados

Para modelar el lenguaje natural mediante una Cadena de Markov de primer orden, cada unidad léxica del corpus se representa como un estado discreto dentro de un conjunto finito denominado **vocabulario** $V$.

Dado un corpus de entrenamiento $\mathcal{D}$ compuesto por un conjunto de oraciones, definimos el vocabulario $V$ como el conjunto ordenado de todas las palabras distintas observadas en $\mathcal{D}$, extendido únicamente con el símbolo terminal `</s>`:

$$V = \{w_{(1)}, w_{(2)}, \dots, w_{(k)}, \texttt{</s>}\}$$

donde $w_{(1)} < w_{(2)} < \dots < w_{(k)}$ siguen orden lexicográfico y la cardinalidad del espacio de estados es $|V| = k + 1$.

* **Por qué `</s>` pertenece a $V$:** el marcador de fin de oración es un evento predecible; el modelo debe asignar una probabilidad $P(\texttt{</s>} \mid w_{i-1})$ para determinar cuándo detener la generación de texto.
* **Por qué `<s>` no pertenece a $V$:** el marcador de inicio nunca aparece como palabra *siguiente* ni puede generarse en medio o al final de una secuencia. En cambio, `<s>` forma parte del conjunto de **contextos** posibles $C_{\text{estados}} = \{\texttt{<s>}\} \cup (V \setminus \{\texttt{</s>}\})$ que indexan las filas de la matriz de transición $P$.

## 4.2 Tokenización y marcadores `<s>`, `</s>`

Antes de extraer frecuencias, toda oración en texto plano pasa por una etapa determinista de **normalización** (`modelo.normalizar`) y **tokenización** (`modelo.tokenizar`) para reducir la dispersión léxica:

1. **Conversión a minúsculas:** se unifican variantes tipográficas (por ejemplo, `"El"` y `"el"` pasan a ser el mismo token).
2. **Filtrado de caracteres:** se conservan exclusivamente caracteres alfabéticos (`isalpha`, preservando vocales con tilde y la letra `ñ`), dígitos (`isdigit`) y espacios en blanco (`isspace`), descartando signos de puntuación o símbolos especiales.
3. **Colapso de espacios:** múltiples espacios consecutivos se reducen a un único espacio simple y se eliminan espacios iniciales y finales.
4. **Segmentación y delimitación:** la cadena resultante se divide por espacios en una lista de tokens $[w_1, w_2, \dots, w_n]$ y se envuelve con los marcadores especiales:

$$\text{Tokenizar}(\text{oración}) = [\texttt{<s>}, w_1, w_2, \dots, w_n, \texttt{</s>}]$$

Si una oración está vacía o solo contiene signos de puntuación, produce la secuencia mínima $[\texttt{<s>}, \texttt{</s>}]$. Estos marcadores permiten modelar formalmente la distribución de inicio de oración $P(w_1 \mid \texttt{<s>})$ y la probabilidad de cierre $P(\texttt{</s>} \mid w_n)$ dentro de la misma matriz de transición.

## 4.3 Probabilidad condicional por conteo

En un modelo de **bigramas** (Cadena de Markov de primer orden), la probabilidad conjunta de una secuencia de tokens $w_1, w_2, \dots, w_n$ se factoriza mediante la regla de la cadena aplicando la propiedad de Markov:

$$P(w_1, w_2, \dots, w_n) \approx \prod_{i=1}^{n+1} P(w_i \mid w_{i-1})$$

con $w_0 = \texttt{<s>}$ y $w_{n+1} = \texttt{</s>}$.

Para estimar cada probabilidad de transición $P(w_i \mid w_{i-1})$ a partir del corpus, se emplea el **Estimador de Máxima Verosimilitud (MLE, *Maximum Likelihood Estimation*)**, que calcula la frecuencia relativa del par ordenado $(w_{i-1}, w_i)$ respecto a todas las apariciones del contexto $w_{i-1}$:

$$P_{\text{MLE}}(w_i \mid w_{i-1}) = \frac{C(w_{i-1}, w_i)}{C(w_{i-1})}$$

donde:
* $C(w_{i-1}, w_i)$ es el número de veces que el token $w_i$ aparece inmediatamente después de $w_{i-1}$.
* $C(w_{i-1}) = \sum_{w \in V} C(w_{i-1}, w)$ es el conteo total de apariciones de $w_{i-1}$ como palabra previa.

Esta formulación garantiza que cada fila de la matriz de transición sea una distribución de probabilidad válida ($\sum_{w \in V} P_{\text{MLE}}(w \mid w_{i-1}) = 1$), siempre que $C(w_{i-1}) > 0$.

## 4.4 Suavizado de Laplace

El estimador MLE presenta una limitación crítica en corpus finitos: si un bigrama $(w_{i-1}, w_i)$ válido en el idioma no apareció durante el entrenamiento, su conteo es $C(w_{i-1}, w_i) = 0$ y, en consecuencia, $P_{\text{MLE}}(w_i \mid w_{i-1}) = 0$. Al evaluar una oración completa mediante el producto de probabilidades condicionales, un único bigrama no observado anula la probabilidad total de toda la frase ($\prod P = 0$).

Para resolver este problema de dispersión (*sparsity*), se aplica el **suavizado de Laplace (o suavizado $+1$)**, que suma una unidad ficticia a cada posible transición desde $w_{i-1}$ hacia todos los estados de $V$:

$$P_{\text{Laplace}}(w_i \mid w_{i-1}) = \frac{C(w_{i-1}, w_i) + 1}{C(w_{i-1}) + |V|}$$

### Propiedades matemáticas del suavizado de Laplace
1. **Eliminación de probabilidades nulas:** dado que $C(w_{i-1}, w_i) \ge 0$ y $|V| \ge 1$, se cumple estrictamente que $P_{\text{Laplace}}(w_i \mid w_{i-1}) > 0$ para todo $w_i \in V$.
2. **Conservación de la suma unitaria:** al sumar $1$ en el numerador para cada uno de los $|V|$ posibles tokens siguientes, el denominador se incrementa exactamente en $|V|$, manteniendo normalizada cada fila de la matriz:

$$\sum_{w \in V} P_{\text{Laplace}}(w \mid w_{i-1}) = \frac{\sum_{w \in V} C(w_{i-1}, w) + \sum_{w \in V} 1}{C(w_{i-1}) + |V|} = \frac{C(w_{i-1}) + |V|}{C(w_{i-1}) + |V|} = 1$$

3. **Distribución uniforme ante contextos no vistos:** si un contexto nunca apareció ($C(w_{i-1}) = 0$), la fórmula se reduce naturalmente a $P_{\text{Laplace}}(w_i \mid w_{i-1}) = \frac{1}{|V|}$, evitando divisiones por cero.

## 4.5 Supuestos del modelo

El modelamiento de lenguaje mediante bigramas se sustenta en cuatro supuestos fundamentales:

1. **Propiedad de Markov de primer orden (horizonte local):** la probabilidad de observar la palabra $w_i$ depende exclusivamente de la palabra inmediatamente anterior $w_{i-1}$ y es condicionalmente independiente de todo el historial previo:
   $$P(w_i \mid \texttt{<s>}, w_1, \dots, w_{i-1}) = P(w_i \mid w_{i-1})$$
2. **Homogeneidad temporal (estacionariedad):** las probabilidades de transición $P(w_i \mid w_{i-1})$ son invariantes respecto a la posición $i$ que ocupa el bigrama dentro de la oración.
3. **Vocabulario cerrado ($V$ fijo):** todo token predecible pertenece al espacio de estados $V$ extraído del corpus de entrenamiento; el modelo no genera palabras fuera de $V$ (*out-of-vocabulary*).
4. **Independencia entre oraciones:** cada oración delimitada por `<s>` y `</s>` se trata como una realización independiente de la Cadena de Markov, sin arrastrar contexto de una oración a la siguiente.