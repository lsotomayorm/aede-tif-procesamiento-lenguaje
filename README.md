# Procesamiento de lenguaje con Cadenas de Markov

Autocompletado, predicción de palabras y generación de texto con un **modelo de bigramas** (cadena de Markov de primer orden). Trabajo final del grupo.

Este README es el **contrato** del proyecto. Cada integrante:

1. clona el repositorio,
2. se cambia a **su rama**,
3. lee **su contrato** (más abajo),
4. implementa **solo sus archivos** (código, tests propios y su sección del informe),
5. abre un Pull Request a `main`.

Si cada integrante toca solo sus archivos y respeta las firmas, los merges salen limpios y sin conflictos.

---

## Índice

1. [Inicio rápido](#1-inicio-rápido)
2. [Reparto: integrantes, ramas y archivos](#2-reparto-integrantes-ramas-y-archivos)
3. [Reglas para un merge limpio](#3-reglas-para-un-merge-limpio)
4. [Decisiones fijas del modelo](#4-decisiones-fijas-del-modelo)
5. [Glosario y notación](#5-glosario-y-notación)
6. [Contratos por integrante](#6-contratos-por-integrante)
7. [Ejemplo de referencia (valores esperados)](#7-ejemplo-de-referencia-valores-esperados)
8. [Tests](#8-tests)
9. [Informe final](#9-informe-final)
10. [Cómo cambiar el contrato](#10-cómo-cambiar-el-contrato)
11. [Demo web para la exposición](#11-demo-web-para-la-exposición)

---

## 1. Inicio rápido

Requisitos: **Python 3.10 o superior** y **git**. El código usa solo la biblioteca estándar; `pytest` sirve para los tests.

```bash
git clone <URL-del-repo> procesamiento_lenguaje
cd procesamiento_lenguaje
git switch integrante-N-<tema>        # tu rama, ver tabla de la sección 2

# Entorno virtual (Windows)
py -m venv .venv
.venv\Scripts\activate
# Entorno virtual (Linux/macOS)
# python3 -m venv .venv && source .venv/bin/activate

pip install -r requirements-dev.txt
pytest                                 # todo lo no implementado sale como SKIPPED
python -m markov_nlp                   # demo en consola con el corpus del informe
python -m markov_nlp web               # aplicación web de la demo (ver sección 11)
```

Si `python -m markov_nlp` no encuentra el paquete, ejecútalo con `PYTHONPATH=src` (Linux/macOS) o con `set PYTHONPATH=src` (Windows) antes.

---

## 2. Reparto: integrantes, ramas y archivos

| # | Tema | Rama | Archivos propios (solo tú los editas) |
|---|---|---|---|
| 1 | Introducción y contexto del problema | `integrante-1-introduccion` | `docs/01_introduccion.md`, `docs/img/01-*` |
| 2 | Justificación y relación con computación | `integrante-2-justificacion` | `docs/02_justificacion.md`, `docs/img/02-*` |
| 3 | Fundamentos teóricos básicos | `integrante-3-fundamentos` | `docs/03_fundamentos.md`, `docs/img/03-*` |
| 4 | Modelamiento matemático (bigramas) | `integrante-4-modelamiento` | `src/markov_nlp/modelo.py`, `tests/integrante_4/`, `docs/04_modelamiento.md`, `docs/img/04-*` |
| 5 | Diseño del algoritmo | `integrante-5-algoritmo` | `src/markov_nlp/algoritmo.py`, `tests/integrante_5/`, `docs/05_algoritmo.md`, `docs/img/05-*` |
| 6 | Ejemplo práctico: entrenamiento y matriz | `integrante-6-ejemplo-entrenamiento` | `src/markov_nlp/ejemplo.py`, `tests/integrante_6/`, `docs/06_ejemplo_entrenamiento.md`, `docs/img/06-*` |
| 7 | Ejemplo práctico: predicción, conclusiones y formato | `integrante-7-prediccion-formato` | `src/markov_nlp/simulacion.py`, `src/markov_nlp/__main__.py`, `tests/integrante_7/`, `docs/00_portada_indice.md`, `docs/07_ejemplo_prediccion.md`, `docs/08_conclusiones.md`, `docs/99_referencias.md`, `docs/img/07-*` |

**Archivos de contrato** (ningún integrante los edita en su rama): `README.md`, `src/markov_nlp/tipos.py`, `src/markov_nlp/__init__.py`, `tests/conftest.py`, `tests/contrato/`, `scripts/`, `pyproject.toml`, `requirements-dev.txt`, `.github/`, `.gitignore`, `.gitattributes`.

### Dependencias entre integrantes

```
Código:   4 (modelo) ──► 5 (algoritmo) ──► 6 (ejemplo) ──► 7 (simulación)
Informe:  1 ──► 2          3 (notación) ──► 4          6 (corpus/matriz) ──► 7
```

**No hace falta esperar a nadie.** Cada uno programa contra las firmas del contrato. Mientras una dependencia no esté en `main`, los tests que la usan salen como **SKIPPED (pendiente)**, y se activan solos cuando esa parte se mergea.

---

## 3. Reglas para un merge limpio

1. **Solo edita tus archivos** (tabla anterior). Si necesitas algo de otro integrante, pídeselo o abre un issue; no lo edites tú.
2. **No cambies firmas, nombres ni tipos de retorno** de las funciones del contrato. Puedes agregar funciones auxiliares **privadas** (que empiecen con `_`) dentro de tu archivo.
3. **No modifiques los tests de `tests/contrato/`.** Si crees que un test está mal, avisa (ver sección 10). Tus tests extra van en `tests/integrante_N/`.
4. **Imágenes** con el prefijo de tu número: `docs/img/05-diagrama-flujo.png`.
5. **Antes del PR**, trae lo último de `main` y corre los tests:
   ```bash
   git switch integrante-N-<tema>
   git pull origin main          # trae los cambios de main a tu rama
   pytest
   git push origin integrante-N-<tema>
   ```
6. **PR a `main`** con la plantilla (checklist). Puede mergearse en cualquier orden, pero el orden recomendado es 4 → 5 → 6 → 7 para que los tests se vayan activando.
7. Mensajes de commit con prefijo: `[I5] pseudocódigo de ConstruirMatriz`.

---

## 4. Decisiones fijas del modelo

Estas decisiones las asumen **todos** (código e informe):

| Decisión | Valor |
|---|---|
| Orden del modelo | Bigramas (cadena de Markov de primer orden) |
| Normalización | Minúsculas; se elimina todo lo que no sea letra, dígito o espacio; **se conservan tildes y ñ** |
| Separación | Por espacios, después de normalizar |
| Marcadores | `<s>` al inicio y `</s>` al final de cada oración |
| Vocabulario **V** (columnas) | Palabras del corpus en orden `sorted()` + `</s>` al final. **`<s>` no está en V** |
| Contextos (filas) | `<s>` + palabras en orden `sorted()`. **`</s>` no es contexto** |
| Probabilidad sin suavizado | MLE: `P(b|a) = C(a,b) / C(a)` |
| Suavizado | Laplace (+1): `P(b|a) = (C(a,b)+1) / (C(a)+|V|)` |
| Palabras fuera del vocabulario | No hay `<UNK>`: si se pide una palabra que no es contexto → `ValueError` |
| Autocompletado | Top-k por probabilidad descendente, empates en orden alfabético, nunca sugiere `</s>` |
| Generación | Ruleta (transformada inversa) recorriendo V en su orden; termina en `</s>` o en `max_palabras` |
| Lenguaje | Python ≥ 3.10, solo biblioteca estándar |

---

## 5. Glosario y notación

Se usa en el informe **y** en el código:

| Símbolo | Significado | En código |
|---|---|---|
| `V`, `\|V\|` | Vocabulario (espacio de estados) y su tamaño | `modelo.vocabulario`, `len(...)` |
| `<s>`, `</s>` | Inicio y fin de oración | `INICIO`, `FIN` (en `tipos.py`) |
| `C(a, b)` | Veces que `b` sigue inmediatamente a `a` | `modelo.conteo_bigramas[a][b]` |
| `C(a)` | Veces que `a` aparece como contexto (suma de su fila) | `modelo.conteo_contexto[a]` |
| `P`, `p_ab = P(b \| a)` | Matriz de transición | `modelo.matriz[a][b]` |
| `X_t` | Estado (palabra) en la posición t | — |
| `k` | Número de sugerencias del autocompletado | parámetro `k` |
| `u` | Número aleatorio uniforme en [0, 1) | parámetro `u` |
| `N` | Número de tokens del corpus | — |

---

## 6. Contratos por integrante

Los tipos compartidos están en `src/markov_nlp/tipos.py`:

```python
INICIO = "<s>"
FIN = "</s>"

@dataclass(frozen=True)
class ModeloBigramas:
    vocabulario: list[str]                       # V: palabras sorted() + FIN
    contextos: list[str]                         # INICIO + palabras sorted()
    conteo_bigramas: dict[str, dict[str, int]]   # C(a,b), solo pares observados
    conteo_contexto: dict[str, int]              # C(a) para cada contexto
    matriz: dict[str, dict[str, float]]          # P densa: todas las filas x todas las columnas
    laplace: bool                                # True = Laplace, False = MLE

@dataclass(frozen=True)
class PasoGeneracion:
    contexto: str; u: float; palabra: str; probabilidad: float
```

**Invariantes de `ModeloBigramas`:** cada fila de `matriz` tiene una entrada por cada elemento de `vocabulario` y suma 1. `conteo_contexto` tiene una entrada por cada elemento de `contextos`.

### Integrante 1: Introducción y contexto del problema

Entregable: `docs/01_introduccion.md`.

- Problema del lenguaje secuencial en computación.
- Evolución histórica breve: de los teclados predictivos T9 a los asistentes actuales.
- **Tabla comparativa de las 4 sub-aplicaciones** (autocompletado, predicción, generación y voz), con las columnas entrada, salida, modelo y ejemplo real. El Integrante 2 la cita.

### Integrante 2: Justificación y relación con computación

Entregable: `docs/02_justificacion.md`.

- Por qué Markov sirve para texto (memoria limitada / contexto local).
- Ventajas computacionales (rapidez y bajo costo).
- Limitaciones frente a las redes neuronales.
- **Cuadro comparativo Markov vs. enfoques modernos** (Transformers).

### Integrante 3: Fundamentos teóricos básicos

Entregable: `docs/03_fundamentos.md`.

- Definición intuitiva y formal de Cadena de Markov.
- Propiedad de Markov de primer orden y de orden n.
- Espacio de estados y matriz de transición P.
- **1 diagrama de estados simple** (clima o 3 palabras).
- **Exporta la notación** de la sección 5, que el Integrante 4 reutiliza tal cual.

### Integrante 4: Modelamiento matemático (bigramas)

Entregables: `src/markov_nlp/modelo.py` y `docs/04_modelamiento.md`. El documento explica las mismas reglas que implementa el código: V como espacio de estados, `<s>`/`</s>`, MLE y Laplace, y los supuestos.

| Función | Parámetros | Retorna | Errores |
|---|---|---|---|
| `normalizar(texto)` | `str` | `str` normalizado (ver sección 4) | — |
| `tokenizar(oracion)` | `str` | `list[str]` = `[INICIO, w1, ..., wn, FIN]`; si queda vacía, `[INICIO, FIN]` | — |
| `construir_vocabulario(oraciones)` | `list[list[str]]` tokenizadas | `list[str]` = palabras `sorted()` + `[FIN]` | — |
| `probabilidad_mle(c_ab, c_a)` | `int, int` | `float` = `c_ab / c_a` | `ValueError` si `c_a <= 0` o hay negativos |
| `probabilidad_laplace(c_ab, c_a, tam_v)` | `int, int, int` | `float` = `(c_ab+1)/(c_a+tam_v)` | `ValueError` si `tam_v <= 0` o hay negativos |

Ejemplos: `normalizar("¡El Niño, comió 2 panes!") == "el niño comió 2 panes"` · `tokenizar("El gato duerme.") == ["<s>","el","gato","duerme","</s>"]` · `probabilidad_laplace(2, 3, 8) == 3/11`.

### Integrante 5: Diseño del algoritmo

Entregables: `src/markov_nlp/algoritmo.py` y `docs/05_algoritmo.md` (diagrama de flujo, pseudocódigo de `ConstruirMatriz(corpus)` y `PredecirSiguientePalabra(palabra_actual, k)`, explicación línea por línea y complejidad).

Usa: `modelo.normalizar`, `modelo.tokenizar`, `modelo.construir_vocabulario`, `modelo.probabilidad_mle` y `modelo.probabilidad_laplace`.

| Función (≈ pseudocódigo) | Parámetros | Retorna | Errores |
|---|---|---|---|
| `construir_matriz(corpus, laplace=True)` ≈ `ConstruirMatriz` | `list[str]` (oraciones en texto), `bool` | `ModeloBigramas` con todos los invariantes. Ignora oraciones vacías | `ValueError` si el corpus no tiene palabras |
| `predecir_siguiente_palabra(modelo, palabra_actual, k=3)` ≈ `PredecirSiguientePalabra` | `ModeloBigramas, str, int` | `list[tuple[str, float]]` con como máximo k pares; solo P > 0; nunca `FIN`; orden P desc y luego alfabético | `ValueError` si `k < 1` o la palabra no es contexto |
| `muestrear_siguiente_palabra(modelo, palabra_actual, u)` | `ModeloBigramas, str, float` | `str`: el primer `b` de V (en su orden) con P acumulada > `u` | `ValueError` si `u ∉ [0,1)` o no es contexto |
| `generar_frase(modelo, aleatorios=None, semilla=None, max_palabras=20)` | lista de `u` **o** semilla | `list[str]` que empieza en `INICIO` y termina en `FIN` (si llegó) | `ValueError` si se acaban los `aleatorios` o `max_palabras < 1` |

`palabra_actual` se normaliza (`"El"` → `"el"`), salvo que sea `INICIO`.

### Integrante 6: Ejemplo práctico: entrenamiento y matriz

Entregables: `src/markov_nlp/ejemplo.py` y `docs/06_ejemplo_entrenamiento.md`. El documento incluye el corpus, su tokenización, la tabla de conteos, la matriz grande y clara, y el grafo dirigido con probabilidades.

Usa: `algoritmo.construir_matriz`.

| Función | Retorna | Requisitos |
|---|---|---|
| `corpus_ejemplo()` | `list[str]` con **exactamente 4 oraciones** en español | `"el"` debe tener **≥ 3 sucesores distintos** (lo necesita el Integrante 7) |
| `construir_ejemplo(laplace=True)` | `ModeloBigramas` del corpus de ejemplo | — |
| `tabla_conteos(modelo)` | `str` Markdown: filas = `contextos`, columnas = `vocabulario`, celdas = `C(a,b)` (con ceros) | `len(contextos) + 2` líneas, todas empiezan con `\|` |
| `tabla_matriz(modelo, decimales=3)` | `str` Markdown con el mismo formato y las probabilidades | igual que arriba |
| `grafo_dot(modelo, decimales=2)` | `str` Graphviz DOT que empieza con `digraph`, con un arco `"a" -> "b" [label="0.67"];` por cada par **observado** | nº de `->` = nº de pares con `C > 0` |

El DOT se puede convertir a imagen con <https://dreampuf.github.io/GraphvizOnline> o con `dot -Tpng grafo.dot -o docs/img/06-grafo.png`.

### Integrante 7: Ejemplo práctico: predicción, conclusiones y formato

Entregables: `src/markov_nlp/simulacion.py`, `src/markov_nlp/__main__.py`, `docs/07_ejemplo_prediccion.md`, `docs/08_conclusiones.md`, `docs/00_portada_indice.md` y `docs/99_referencias.md`, además de unificar el formato del informe.

Usa: `algoritmo.*` y `ejemplo.construir_ejemplo`.

| Función | Retorna | Errores |
|---|---|---|
| `probabilidad_conjunta(modelo, tokens)` | `float` = producto de `P(t_i \| t_{i-1})` | `ValueError` si no empieza en `INICIO`, si tiene menos de 2 tokens o si hay tokens fuera del modelo |
| `traza_generacion(modelo, aleatorios, max_palabras=20)` | `list[PasoGeneracion]`; cumple `[INICIO] + [p.palabra ...] == generar_frase(...)` con los mismos `aleatorios` | los mismos que `generar_frase` |
| `reporte_autocompletado(modelo, palabra_actual, k=3)` | `str` Markdown con cada sugerencia (en orden), su conteo y su probabilidad | — |
| `reporte_generacion(modelo, aleatorios)` | `str` Markdown con la traza paso a paso y la probabilidad conjunta | — |

Casos del informe:

1. Top-3 tras escribir `"el"`.
2. Generación de una frase nueva con números `u` fijos, para que el cálculo sea reproducible a mano.

---

## 7. Ejemplo de referencia (valores esperados)

Este corpus de prueba está en `tests/conftest.py`. **No es el corpus del informe** (ese lo define el Integrante 6); sirve para que todos verifiquen su código con los mismos números.

```
El gato come pescado.
El perro come carne.
El gato duerme.
```

- V = `[carne, come, duerme, el, gato, perro, pescado, </s>]`, |V| = 8
- Contextos = `[<s>, carne, come, duerme, el, gato, perro, pescado]`
- Conteos: `C(<s>,el)=3` · `C(el,gato)=2` · `C(el,perro)=1` · `C(gato,come)=1` · `C(gato,duerme)=1` · `C(come,pescado)=1` · `C(come,carne)=1` · `C(perro,come)=1` · `C(pescado,</s>)=1` · `C(carne,</s>)=1` · `C(duerme,</s>)=1`

| | MLE | Laplace |
|---|---|---|
| P(gato \| el) | 2/3 | (2+1)/(3+8) = 3/11 |
| P(perro \| el) | 1/3 | 2/11 |
| P(come \| el) | 0 | 1/11 |

- Top-3 tras `"el"` (Laplace): `gato 3/11`, `perro 2/11`, `carne 1/11` (empate en 1/11, gana el orden alfabético).
- Top-3 tras `"el"` (MLE): `gato`, `perro` (solo 2, porque el resto tiene P = 0).
- Ruleta en la fila `el` con Laplace (pesos /11 en el orden de V: 1,1,1,1,3,2,1,1): `u=0.0 → carne`, `u=0.5 → gato`, `u=0.99 → </s>`.
- `generar_frase(MLE, aleatorios=[0,0,0,0,0])` = `<s> el gato come carne </s>`, con probabilidad conjunta `1 · 2/3 · 1/2 · 1/2 · 1 = 1/6`.

---

## 8. Tests

- `tests/contrato/`: tests de aceptación del contrato. **No se modifican.** Tu parte está terminada cuando los tuyos pasan (dejan de salir SKIPPED).
- `tests/integrante_N/`: tus tests propios (opcionales).
- Una función sin implementar lanza `NotImplementedError` y su test sale como **SKIPPED (pendiente)**, así `main` siempre está en verde.
- GitHub Actions corre `pytest` en cada push y en cada PR (`.github/workflows/tests.yml`).

```bash
pytest                                     # todo
pytest tests/contrato/test_contrato_5_algoritmo.py -v   # solo el contrato del Integrante 5
```

---

## 9. Informe final

Cada sección del informe es un archivo de `docs/`. Para unirlas en un solo documento:

```bash
python scripts/unir_informe.py   # genera build/informe.md (y build/informe.docx si tienes pandoc)
```

- Cada archivo de `docs/` trae, en un comentario al inicio, la **checklist de lo que debe contener** esa sección.
- Las imágenes se referencian así: `![Diagrama de flujo](img/05-diagrama-flujo.png)`.
- Las referencias: cada integrante agrega sus fuentes al final de su sección, en un comentario que empiece con `REF:`, y el Integrante 7 las consolida en `docs/99_referencias.md` (un solo formato: APA 7).

---

## 10. Cómo cambiar el contrato

Si una firma, una decisión de la sección 4 o un test de contrato tiene que cambiar:

1. Se avisa al grupo y se acuerda el cambio.
2. Se crea una rama `contrato/<descripcion>` desde `main`, que cambia **a la vez** el README, `tipos.py` o los stubs y los tests de `tests/contrato/`.
3. Se mergea a `main` y **todos** hacen `git pull origin main` en su rama.

Nunca se cambia el contrato dentro de la rama de un integrante: es la causa número uno de merges con conflictos.

---

## 11. Demo web para la exposición

### Cómo abrirla (para todo el grupo)

Requisitos: Python 3.10 o superior. No hay que instalar ninguna biblioteca: la app usa solo la biblioteca estándar.

```bash
# 1. Traer lo último
git switch main
git pull origin main

# 2. (Una sola vez) instalar el paquete en modo editable
pip install -e .

# 3. Abrir la app (se abre sola en el navegador)
python -m markov_nlp web          # http://127.0.0.1:8000
python -m markov_nlp web 8080     # si el puerto 8000 está ocupado
```

Para cerrarla: `Ctrl+C` en la terminal.

Si sale `No module named markov_nlp`, es que el paso 2 no se hizo. Otra opción sin instalar nada es indicarle a Python dónde está el paquete:

- Git Bash / Linux / macOS: `PYTHONPATH=src python -m markov_nlp web`
- cmd de Windows: `set PYTHONPATH=src` y luego `python -m markov_nlp web`
- PowerShell: `$env:PYTHONPATH="src"; python -m markov_nlp web`

### Cómo usarla

La página tiene tres paneles. Orden sugerido para la exposición:

1. **Corpus y matriz.** El cuadro de la izquierda trae las 4 oraciones del informe. Se pueden escribir otras (una por línea, con palabras nuevas) y pulsar «Entrenar modelo»; «Corpus del informe» restaura el original. La matriz P aparece como mapa de calor; al pasar el mouse por una celda se ve la fracción (por ejemplo `3/6`). El interruptor **MLE / Laplace (+1)** de arriba a la derecha cambia el suavizado: con Laplace desaparecen los ceros.
2. **Autocompletado.** Escribir en el cuadro tipo teléfono. Se resalta en la matriz la fila de la última palabra completa y aparecen las 3 sugerencias con su cálculo `C(a,b)/C(a)`. Si se teclea parte de una palabra se filtran por prefijo («el p» → perro). Clic en una sugerencia para completarla. Una palabra que no está en el corpus muestra un error: es el vocabulario cerrado del modelo.
3. **Generación.** Con los `u` del informe (`0.42, 0.58, 0.35, 0.77, 0.84, 0.83`) y MLE sale «el niño mira el perro», con P = 1/36. Cada paso muestra la ruleta: la fila dividida en tramos y la marca de `u`. «Al azar» genera con una semilla nueva.

### Demo en consola (sin navegador)

```bash
python -m markov_nlp     # corpus, conteos, matrices, Top-3 tras "el" y generación paso a paso
```

### API (para quien quiera ver el código)

Archivos: `src/markov_nlp/web.py` (servidor y API) y `src/markov_nlp/static/index.html` (página). La API es JSON y sin estado: cada petición manda el corpus.

| Método y ruta | Cuerpo | Respuesta |
|---|---|---|
| `GET /api/ejemplo` | — | `{corpus}` |
| `POST /api/modelo` | `{corpus, laplace}` | `{vocabulario, contextos, conteo_bigramas, conteo_contexto, matriz, tam_v, tokens}` |
| `POST /api/predecir` | `{corpus, laplace, palabra, k, prefijo}` | `{contexto, conteo_contexto, sugerencias: [{palabra, probabilidad, conteo}]}` |
| `POST /api/generar` | `{corpus, laplace, aleatorios \| semilla, max_palabras}` | `{frase, tokens, probabilidad_conjunta, pasos: [{contexto, u, palabra, probabilidad, tramos}]}` |

Una palabra fuera del vocabulario devuelve `400` con `{"error": ...}`. Tests: `tests/demo/test_web.py`.
