"""Tipos y constantes compartidos por todo el proyecto.

ARCHIVO DE CONTRATO: no se modifica en las ramas de los integrantes.
Cualquier cambio se acuerda en grupo y entra a `main` en un PR propio
(ver README, sección "Cómo cambiar el contrato").
"""
from __future__ import annotations

from dataclasses import dataclass

# Marcadores de inicio y fin de oración.
INICIO = "<s>"
FIN = "</s>"

# Alias de tipos usados en las firmas de los contratos.
Corpus = list[str]       # oraciones en texto plano, una por elemento
Oracion = list[str]      # oración tokenizada: [INICIO, w1, ..., wn, FIN]


@dataclass(frozen=True)
class ModeloBigramas:
    """Modelo de lenguaje de bigramas entrenado (lo construye el Integrante 5).

    Atributos
    ---------
    vocabulario:
        Espacio de estados V que puede aparecer como *siguiente* token:
        las palabras del corpus en orden `sorted()` y, al final, FIN.
        INICIO no pertenece a V.  |V| = len(vocabulario).
    contextos:
        Estados que pueden aparecer como *palabra actual* (filas de la matriz):
        INICIO seguido de las palabras en orden `sorted()`.  FIN no es contexto.
    conteo_bigramas:
        conteo_bigramas[a][b] = C(a, b), número de veces que b sigue a a.
        Solo contiene pares observados (C > 0).
    conteo_contexto:
        conteo_contexto[a] = C(a) = suma de la fila a = veces que a aparece
        como contexto. Tiene una entrada por cada elemento de `contextos`.
    matriz:
        Matriz de transición P, densa: matriz[a][b] = P(b | a) para todo
        a en `contextos` y b en `vocabulario` (incluye los ceros).
        Cada fila suma 1 (tolerancia 1e-9).
    laplace:
        True si `matriz` se calculó con suavizado de Laplace (+1);
        False si es máxima verosimilitud (MLE) sin suavizado.
    """

    vocabulario: list[str]
    contextos: list[str]
    conteo_bigramas: dict[str, dict[str, int]]
    conteo_contexto: dict[str, int]
    matriz: dict[str, dict[str, float]]
    laplace: bool


@dataclass(frozen=True)
class PasoGeneracion:
    """Un paso de la generación de texto (lo usa el Integrante 7).

    contexto:     palabra actual (la primera vez es INICIO).
    u:            número aleatorio en [0, 1) usado en la ruleta.
    palabra:      token elegido (puede ser FIN).
    probabilidad: P(palabra | contexto) según la matriz del modelo.
    """

    contexto: str
    u: float
    palabra: str
    probabilidad: float
