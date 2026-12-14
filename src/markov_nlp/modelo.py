"""Integrante 4 - Modelamiento matemático (bigramas).

Dueño: Integrante 4 (rama `integrante-4-modelamiento`).
Implementa las funciones respetando las firmas y docstrings: son el contrato
que usan los integrantes 5, 6 y 7. Ver README, sección "Contrato del Integrante 4".
"""
from __future__ import annotations

from markov_nlp.tipos import FIN, INICIO  # noqa: F401  (se usarán al implementar)


def normalizar(texto: str) -> str:
    """Normaliza un texto.

    Reglas, en este orden:
      1. Convierte todo a minúsculas.
      2. Elimina todo carácter que no sea letra (str.isalpha), dígito
         (str.isdigit) o espacio en blanco. Las tildes y la ñ se conservan
         porque son letras.
      3. Une los espacios repetidos en uno y quita los de los extremos.

    Ejemplo: "¡El Niño, comió 2 panes!"  ->  "el niño comió 2 panes"
    """
    raise NotImplementedError("Integrante 4: normalizar")


def tokenizar(oracion: str) -> list[str]:
    """Normaliza una oración y la separa por espacios, agregando los marcadores.

    Ejemplo: "El gato duerme."  ->  ["<s>", "el", "gato", "duerme", "</s>"]
    Una oración vacía (o que queda vacía al normalizar) devuelve [INICIO, FIN].
    """
    raise NotImplementedError("Integrante 4: tokenizar")


def construir_vocabulario(oraciones: list[list[str]]) -> list[str]:
    """Construye el espacio de estados V a partir de oraciones ya tokenizadas.

    Devuelve las palabras distintas (sin INICIO ni FIN) en orden `sorted()`
    y agrega FIN al final.

    Ejemplo: [["<s>", "el", "gato", "</s>"], ["<s>", "el", "can", "</s>"]]
             ->  ["can", "el", "gato", "</s>"]
    """
    raise NotImplementedError("Integrante 4: construir_vocabulario")


def probabilidad_mle(conteo_bigrama: int, conteo_contexto: int) -> float:
    """Máxima verosimilitud: P(wi | wi-1) = C(wi-1, wi) / C(wi-1).

    Lanza ValueError si conteo_contexto <= 0 o si algún conteo es negativo.
    """
    raise NotImplementedError("Integrante 4: probabilidad_mle")


def probabilidad_laplace(conteo_bigrama: int, conteo_contexto: int, tam_vocabulario: int) -> float:
    """Suavizado de Laplace: P(wi | wi-1) = (C(wi-1, wi) + 1) / (C(wi-1) + |V|).

    Lanza ValueError si tam_vocabulario <= 0 o si algún conteo es negativo.
    Con conteo_contexto = 0 devuelve 1 / |V| (distribución uniforme).
    """
    raise NotImplementedError("Integrante 4: probabilidad_laplace")
