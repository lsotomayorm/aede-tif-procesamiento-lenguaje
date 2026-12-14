"""Integrante 7 - Ejemplo práctico: predicción y generación.

Dueño: Integrante 7 (rama `integrante-7-prediccion-formato`).
Usa las funciones de los integrantes 5 y 6. Ver README, sección "Contrato del Integrante 7".
"""
from __future__ import annotations

from markov_nlp.tipos import ModeloBigramas, PasoGeneracion


def probabilidad_conjunta(modelo: ModeloBigramas, tokens: list[str]) -> float:
    """P(w1..wn) = producto de P(t_i | t_{i-1}) para i = 1..len(tokens)-1.

    tokens debe empezar con INICIO y tener al menos 2 elementos.
    Lanza ValueError si no empieza con INICIO, si es muy corta o si algún
    contexto o token no pertenece al modelo.
    """
    raise NotImplementedError("Integrante 7: probabilidad_conjunta")


def traza_generacion(modelo: ModeloBigramas, aleatorios: list[float], max_palabras: int = 20) -> list[PasoGeneracion]:
    """Misma generación que algoritmo.generar_frase(modelo, aleatorios, max_palabras=...)
    pero devolviendo un PasoGeneracion por cada paso.

    Invariante: [INICIO] + [p.palabra for p in traza] == generar_frase(...)
    """
    raise NotImplementedError("Integrante 7: traza_generacion")


def reporte_autocompletado(modelo: ModeloBigramas, palabra_actual: str, k: int = 3) -> str:
    """Texto Markdown que explica el Top-k: una fila por sugerencia (en el
    orden de predecir_siguiente_palabra) con la palabra, su conteo y su
    probabilidad. Formato libre, pero cada sugerencia debe aparecer.
    """
    raise NotImplementedError("Integrante 7: reporte_autocompletado")


def reporte_generacion(modelo: ModeloBigramas, aleatorios: list[float]) -> str:
    """Texto Markdown con la traza paso a paso (contexto, u, palabra, P) y la
    probabilidad conjunta de la frase generada. Formato libre.
    """
    raise NotImplementedError("Integrante 7: reporte_generacion")
