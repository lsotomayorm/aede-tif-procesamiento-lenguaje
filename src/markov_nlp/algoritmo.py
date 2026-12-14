"""Integrante 5 - Diseño del algoritmo.

Dueño: Integrante 5 (rama `integrante-5-algoritmo`).
Fase 1 (entrenamiento): construir_matriz  ~ ConstruirMatriz(corpus)
Fase 2 (inferencia):    predecir_siguiente_palabra  ~ PredecirSiguientePalabra(palabra_actual, k)
                        muestrear_siguiente_palabra y generar_frase (generación)
Usa las funciones del Integrante 4 (markov_nlp.modelo).
Ver README, sección "Contrato del Integrante 5".
"""
from __future__ import annotations

from markov_nlp.tipos import FIN, INICIO, ModeloBigramas  # noqa: F401


def construir_matriz(corpus: list[str], laplace: bool = True) -> ModeloBigramas:
    """Entrena el modelo de bigramas a partir de un corpus.

    Pasos: tokenizar cada oración (modelo.tokenizar, se ignoran las oraciones
    que quedan vacías), construir V (modelo.construir_vocabulario), contar
    bigramas C(a, b) y contextos C(a), y calcular la matriz densa P con
    modelo.probabilidad_laplace (si laplace=True) o modelo.probabilidad_mle.

    Devuelve un ModeloBigramas que cumple todos los invariantes de tipos.py.
    Lanza ValueError si el corpus no tiene ninguna palabra.
    """
    raise NotImplementedError("Integrante 5: construir_matriz")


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
    raise NotImplementedError("Integrante 5: predecir_siguiente_palabra")


def muestrear_siguiente_palabra(modelo: ModeloBigramas, palabra_actual: str, u: float) -> str:
    """Un paso de muestreo por ruleta (transformada inversa).

    Recorre modelo.vocabulario en su orden acumulando P(b | palabra_actual)
    y devuelve el primer b cuya probabilidad acumulada sea > u.
    Si por redondeo ninguno lo supera, devuelve el último b con P > 0.
    palabra_actual se trata igual que en predecir_siguiente_palabra.
    Lanza ValueError si u no está en [0, 1) o la palabra no es un contexto.
    """
    raise NotImplementedError("Integrante 5: muestrear_siguiente_palabra")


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
    raise NotImplementedError("Integrante 5: generar_frase")
