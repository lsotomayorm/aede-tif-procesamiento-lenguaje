"""Integrante 5 - Diseño del algoritmo.

Dueño: Integrante 5 (rama `integrante-5-algoritmo`).
Fase 1 (entrenamiento): construir_matriz  ~ ConstruirMatriz(corpus)
Fase 2 (inferencia):    predecir_siguiente_palabra  ~ PredecirSiguientePalabra(palabra_actual, k)
                        muestrear_siguiente_palabra y generar_frase (generación)
Usa las funciones del Integrante 4 (markov_nlp.modelo).
Ver README, sección "Contrato del Integrante 5".
"""
from __future__ import annotations

import random

from markov_nlp import modelo as m4
from markov_nlp.tipos import FIN, INICIO, ModeloBigramas


def construir_matriz(corpus: list[str], laplace: bool = True) -> ModeloBigramas:
    """Entrena el modelo de bigramas a partir de un corpus.

    Pasos: tokenizar cada oración (modelo.tokenizar, se ignoran las oraciones
    que quedan vacías), construir V (modelo.construir_vocabulario), contar
    bigramas C(a, b) y contextos C(a), y calcular la matriz densa P con
    modelo.probabilidad_laplace (si laplace=True) o modelo.probabilidad_mle.

    Devuelve un ModeloBigramas que cumple todos los invariantes de tipos.py.
    Lanza ValueError si el corpus no tiene ninguna palabra.
    """
    # 1. Tokenizar; [INICIO, FIN] significa que la oración quedó vacía.
    oraciones = [m4.tokenizar(o) for o in corpus]
    oraciones = [t for t in oraciones if len(t) > 2]
    if not oraciones:
        raise ValueError("El corpus no tiene ninguna palabra.")

    # 2. Espacio de estados: V (columnas) y contextos (filas).
    vocabulario = m4.construir_vocabulario(oraciones)
    contextos = [INICIO] + vocabulario[:-1]

    # 3. Conteo en una sola pasada: C(a, b) por cada par consecutivo.
    conteo_bigramas: dict[str, dict[str, int]] = {a: {} for a in contextos}
    for tokens in oraciones:
        for a, b in zip(tokens, tokens[1:]):
            fila = conteo_bigramas[a]
            fila[b] = fila.get(b, 0) + 1
    conteo_contexto = {a: sum(conteo_bigramas[a].values()) for a in contextos}

    # 4. Matriz densa P(b | a).
    tam_v = len(vocabulario)
    matriz: dict[str, dict[str, float]] = {}
    for a in contextos:
        c_a = conteo_contexto[a]
        fila_c = conteo_bigramas[a]
        if laplace:
            matriz[a] = {b: m4.probabilidad_laplace(fila_c.get(b, 0), c_a, tam_v) for b in vocabulario}
        else:
            # Todo contexto aparece al menos una vez (le sigue otra palabra o FIN),
            # así que C(a) > 0 y MLE nunca divide entre cero.
            matriz[a] = {b: m4.probabilidad_mle(fila_c.get(b, 0), c_a) for b in vocabulario}

    return ModeloBigramas(
        vocabulario=vocabulario,
        contextos=contextos,
        conteo_bigramas=conteo_bigramas,
        conteo_contexto=conteo_contexto,
        matriz=matriz,
        laplace=laplace,
    )


def _contexto(modelo: ModeloBigramas, palabra_actual: str) -> str:
    """Normaliza la palabra (salvo INICIO) y verifica que sea un contexto (fila)."""
    contexto = palabra_actual if palabra_actual == INICIO else m4.normalizar(palabra_actual)
    if contexto not in modelo.matriz:
        raise ValueError(f"'{palabra_actual}' no es un contexto del modelo (fuera del vocabulario).")
    return contexto


def predecir_siguiente_palabra(modelo: ModeloBigramas, palabra_actual: str, k: int = 3) -> list[tuple[str, float]]:
    """Autocompletado Top-k.

    - Si palabra_actual es INICIO se usa tal cual; si no, se normaliza
      con modelo.normalizar ("El" -> "el").
    - Candidatos: todo el vocabulario EXCEPTO FIN, con probabilidad > 0.
    - Orden: probabilidad descendente; en empate, orden alfabético (sorted).
    - Devuelve como máximo k pares (palabra, probabilidad); puede devolver
      menos si no hay suficientes candidatos con probabilidad > 0.
    Lanza ValueError si k < 1 o si la palabra no es un contexto del modelo.
    """
    if k < 1:
        raise ValueError("k debe ser >= 1.")
    fila = modelo.matriz[_contexto(modelo, palabra_actual)]
    candidatos = [(b, p) for b, p in fila.items() if b != FIN and p > 0]
    candidatos.sort(key=lambda par: (-par[1], par[0]))
    return candidatos[:k]


def muestrear_siguiente_palabra(modelo: ModeloBigramas, palabra_actual: str, u: float) -> str:
    """Un paso de muestreo por ruleta (transformada inversa).

    Recorre modelo.vocabulario en su orden acumulando P(b | palabra_actual)
    y devuelve el primer b cuya probabilidad acumulada sea > u.
    Si por redondeo ninguno lo supera, devuelve el último b con P > 0.
    palabra_actual se trata igual que en predecir_siguiente_palabra.
    Lanza ValueError si u no está en [0, 1) o la palabra no es un contexto.
    """
    if not 0.0 <= u < 1.0:
        raise ValueError("u debe estar en [0, 1).")
    fila = modelo.matriz[_contexto(modelo, palabra_actual)]
    acumulada = 0.0
    ultimo = None
    for b in modelo.vocabulario:
        p = fila[b]
        if p <= 0:
            continue
        acumulada += p
        ultimo = b
        if acumulada > u:
            return b
    return ultimo  # solo por error de redondeo (acumulada ≈ 1 <= u)


def generar_frase(
    modelo: ModeloBigramas,
    aleatorios: list[float] | None = None,
    semilla: int | None = None,
    max_palabras: int = 20,
) -> list[str]:
    """Genera una frase empezando desde INICIO.

    En cada paso toma u del siguiente elemento de `aleatorios` (si se pasa) o
    de random.Random(semilla).random(), y llama a muestrear_siguiente_palabra.
    Termina al elegir FIN o al generar max_palabras palabras (sin contar
    marcadores).
    Devuelve la lista de tokens: empieza con INICIO y termina con FIN si
    se llegó a FIN.
    Lanza ValueError si `aleatorios` se agota antes de terminar o si max_palabras < 1.
    """
    if max_palabras < 1:
        raise ValueError("max_palabras debe ser >= 1.")
    if aleatorios is not None:
        fuente = iter(aleatorios)
    else:
        rng = random.Random(semilla)
        fuente = iter(rng.random, None)  # iterador infinito

    frase = [INICIO]
    palabras = 0
    while palabras < max_palabras:
        try:
            u = next(fuente)
        except StopIteration:
            raise ValueError("Se acabaron los números aleatorios antes de llegar a FIN.") from None
        siguiente = muestrear_siguiente_palabra(modelo, frase[-1], u)
        frase.append(siguiente)
        if siguiente == FIN:
            break
        palabras += 1
    return frase
