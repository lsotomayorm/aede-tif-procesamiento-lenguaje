"""Integrante 6 - Ejemplo práctico: entrenamiento y matriz.

Dueño: Integrante 6 (rama `integrante-6-ejemplo-entrenamiento`).
Usa construir_matriz del Integrante 5. Ver README, sección "Contrato del Integrante 6".
"""
from __future__ import annotations

from markov_nlp.tipos import ModeloBigramas


def corpus_ejemplo() -> list[str]:
    """Devuelve el mini-corpus del informe: exactamente 4 oraciones en español.

    Requisito para el Integrante 7: la palabra "el" debe tener al menos
    3 sucesores distintos (para el Top-3 tras escribir "el").
    """
    raise NotImplementedError("Integrante 6: corpus_ejemplo")


def construir_ejemplo(laplace: bool = True) -> ModeloBigramas:
    """Entrena el modelo con corpus_ejemplo() usando algoritmo.construir_matriz."""
    raise NotImplementedError("Integrante 6: construir_ejemplo")


def tabla_conteos(modelo: ModeloBigramas) -> str:
    """Tabla Markdown de conteos C(a, b).

    Filas: modelo.contextos (en ese orden). Columnas: modelo.vocabulario.
    Celdas: enteros (0 cuando el par no se observó).
    Primera línea: encabezado "| | col1 | col2 | ... |"; segunda: separador;
    luego una línea por contexto. Total de líneas = len(contextos) + 2.
    """
    raise NotImplementedError("Integrante 6: tabla_conteos")


def tabla_matriz(modelo: ModeloBigramas, decimales: int = 3) -> str:
    """Tabla Markdown de la matriz P, mismo formato que tabla_conteos,
    con probabilidades redondeadas a `decimales`.
    """
    raise NotImplementedError("Integrante 6: tabla_matriz")


def grafo_dot(modelo: ModeloBigramas, decimales: int = 2) -> str:
    """Grafo dirigido en formato Graphviz DOT.

    Empieza con "digraph". Un arco por cada par OBSERVADO (C(a, b) > 0),
    escrito como  "a" -> "b" [label="0.67"];  con la probabilidad de la matriz.
    (No se dibujan los arcos que solo existen por Laplace, para que el grafo
    sea legible.)
    """
    raise NotImplementedError("Integrante 6: grafo_dot")
