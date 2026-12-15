"""Integrante 7 - Ejemplo práctico: predicción y generación.

Dueño: Integrante 7 (rama `integrante-7-prediccion-formato`).
Usa las funciones de los integrantes 5 y 6. Ver README, sección "Contrato del Integrante 7".
"""
from __future__ import annotations

from markov_nlp import algoritmo
from markov_nlp import modelo as m4
from markov_nlp.tipos import FIN, INICIO, ModeloBigramas, PasoGeneracion


def probabilidad_conjunta(modelo: ModeloBigramas, tokens: list[str]) -> float:
    """P(w1..wn) = producto de P(t_i | t_{i-1}) para i = 1..len(tokens)-1.

    tokens debe empezar con INICIO y tener al menos 2 elementos.
    Lanza ValueError si no empieza con INICIO, si es muy corta o si algún
    contexto o token no pertenece al modelo.
    """
    if len(tokens) < 2 or tokens[0] != INICIO:
        raise ValueError("La secuencia debe empezar con INICIO y tener al menos 2 tokens.")
    producto = 1.0
    for a, b in zip(tokens, tokens[1:]):
        if a not in modelo.matriz or b not in modelo.matriz[a]:
            raise ValueError(f"El par ({a}, {b}) no pertenece al modelo.")
        producto *= modelo.matriz[a][b]
    return producto


def traza_generacion(modelo: ModeloBigramas, aleatorios: list[float], max_palabras: int = 20) -> list[PasoGeneracion]:
    """Misma generación que algoritmo.generar_frase(modelo, aleatorios, max_palabras=...)
    pero devolviendo un PasoGeneracion por cada paso.

    Invariante: [INICIO] + [p.palabra for p in traza] == generar_frase(...)
    """
    frase = algoritmo.generar_frase(modelo, aleatorios=aleatorios, max_palabras=max_palabras)
    return [
        PasoGeneracion(contexto=a, u=aleatorios[i], palabra=b, probabilidad=modelo.matriz[a][b])
        for i, (a, b) in enumerate(zip(frase, frase[1:]))
    ]


def reporte_autocompletado(modelo: ModeloBigramas, palabra_actual: str, k: int = 3) -> str:
    """Texto Markdown que explica el Top-k: una fila por sugerencia (en el
    orden de predecir_siguiente_palabra) con la palabra, su conteo y su
    probabilidad. Formato libre, pero cada sugerencia debe aparecer.
    """
    sugerencias = algoritmo.predecir_siguiente_palabra(modelo, palabra_actual, k)
    a = palabra_actual if palabra_actual == INICIO else m4.normalizar(palabra_actual)
    c_a = modelo.conteo_contexto[a]
    metodo = "Laplace" if modelo.laplace else "MLE"
    lineas = [
        f"Top-{k} tras escribir «{palabra_actual}» ({metodo}, C({_e(a)}) = {c_a}):",
        "",
        "| # | Sugerencia | C(a, b) | P(b \\| a) |",
        "|---|---|---:|---:|",
    ]
    for i, (b, p) in enumerate(sugerencias, start=1):
        lineas.append(f"| {i} | {b} | {modelo.conteo_bigramas[a].get(b, 0)} | {p:.3f} |")
    if not sugerencias:
        lineas.append("| - | (sin sugerencias) | - | - |")
    return "\n".join(lineas)


def reporte_generacion(modelo: ModeloBigramas, aleatorios: list[float]) -> str:
    """Texto Markdown con la traza paso a paso (contexto, u, palabra, P) y la
    probabilidad conjunta de la frase generada. Formato libre.
    """
    traza = traza_generacion(modelo, aleatorios)
    tokens = [INICIO] + [p.palabra for p in traza]
    lineas = [
        "| Paso | Contexto | u | Palabra elegida | P(palabra \\| contexto) |",
        "|---:|---|---:|---|---:|",
    ]
    for i, p in enumerate(traza, start=1):
        lineas.append(f"| {i} | {_e(p.contexto)} | {p.u:.2f} | {_e(p.palabra)} | {p.probabilidad:.3f} |")
    frase = " ".join(t for t in tokens if t not in (INICIO, FIN))
    conjunta = probabilidad_conjunta(modelo, tokens)
    lineas += ["", f"Frase generada: **{frase}**", "", f"Probabilidad conjunta: {conjunta:.4f}"]
    return "\n".join(lineas)


def _e(token: str) -> str:
    """Escapa < y > para que <s> y </s> se vean en Markdown."""
    return token.replace("<", "&lt;").replace(">", "&gt;")
