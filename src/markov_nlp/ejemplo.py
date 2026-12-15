"""Integrante 6 - Ejemplo práctico: entrenamiento y matriz.

Dueño: Integrante 6 (rama `integrante-6-ejemplo-entrenamiento`).
Usa construir_matriz del Integrante 5. Ver README, sección "Contrato del Integrante 6".
"""
from __future__ import annotations

from markov_nlp import algoritmo
from markov_nlp.tipos import ModeloBigramas

# Mini-corpus del informe (sección 6).
CORPUS = [
    "El gato come pescado.",
    "El perro come carne.",
    "El niño mira el gato.",
    "El gato mira el perro.",
]


def corpus_ejemplo() -> list[str]:
    """Devuelve el mini-corpus del informe: exactamente 4 oraciones en español.

    Requisito para el Integrante 7: la palabra "el" debe tener al menos
    3 sucesores distintos (para el Top-3 tras escribir "el").
    """
    return list(CORPUS)


def construir_ejemplo(laplace: bool = True) -> ModeloBigramas:
    """Entrena el modelo con corpus_ejemplo() usando algoritmo.construir_matriz."""
    return algoritmo.construir_matriz(corpus_ejemplo(), laplace=laplace)


def tabla_conteos(modelo: ModeloBigramas) -> str:
    """Tabla Markdown de conteos C(a, b).

    Filas: modelo.contextos (en ese orden). Columnas: modelo.vocabulario.
    Celdas: enteros (0 cuando el par no se observó).
    Primera línea: encabezado "| | col1 | col2 | ... |"; segunda: separador;
    luego una línea por contexto. Total de líneas = len(contextos) + 2.
    """
    return _tabla(modelo, lambda a, b: str(modelo.conteo_bigramas[a].get(b, 0)))


def tabla_matriz(modelo: ModeloBigramas, decimales: int = 3) -> str:
    """Tabla Markdown de la matriz P, mismo formato que tabla_conteos,
    con probabilidades redondeadas a `decimales`.
    """
    return _tabla(modelo, lambda a, b: f"{modelo.matriz[a][b]:.{decimales}f}")


def grafo_dot(modelo: ModeloBigramas, decimales: int = 2) -> str:
    """Grafo dirigido en formato Graphviz DOT.

    Empieza con "digraph". Un arco por cada par OBSERVADO (C(a, b) > 0),
    escrito como  "a" -> "b" [label="0.67"];  con la probabilidad de la matriz.
    (No se dibujan los arcos que solo existen por Laplace, para que el grafo
    sea legible.)
    """
    lineas = ["digraph markov {", "    rankdir=LR;", '    node [shape=circle];']
    for a in modelo.contextos:
        for b in modelo.vocabulario:
            if modelo.conteo_bigramas[a].get(b, 0) > 0:
                p = modelo.matriz[a][b]
                lineas.append(f'    "{a}" -> "{b}" [label="{p:.{decimales}f}"];')
    lineas.append("}")
    return "\n".join(lineas) + "\n"


def _escapar(celda: str) -> str:
    """Escapa < y > para que <s> y </s> se vean en Markdown/HTML."""
    return celda.replace("<", "&lt;").replace(">", "&gt;")


def _tabla(modelo: ModeloBigramas, celda) -> str:
    """Tabla Markdown: filas = contextos, columnas = vocabulario."""
    encabezado = "| a \\ b | " + " | ".join(_escapar(b) for b in modelo.vocabulario) + " |"
    separador = "|---|" + "---:|" * len(modelo.vocabulario)
    filas = [
        f"| {_escapar(a)} | " + " | ".join(celda(a, b) for b in modelo.vocabulario) + " |"
        for a in modelo.contextos
    ]
    return "\n".join([encabezado, separador, *filas])
