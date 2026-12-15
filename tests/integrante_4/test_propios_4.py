"""Pruebas unitarias adicionales del Integrante 4."""
import pytest

from markov_nlp import modelo
from markov_nlp.tipos import FIN, INICIO


def test_normalizar_conserva_tildes_enie_y_numeros():
    texto = "Año 2026: ¡Pingüino, canción y ñandú!"
    assert modelo.normalizar(texto) == "año 2026 pingüino canción y ñandú"


def test_tokenizar_cadena_vacia():
    assert modelo.tokenizar("") == [INICIO, FIN]
    assert modelo.tokenizar("   ") == [INICIO, FIN]


def test_construir_vocabulario_sin_duplicados_ni_inicio():
    oraciones = [
        [INICIO, "sol", "luna", FIN],
        [INICIO, "luna", "estrella", FIN],
        [INICIO, FIN],
    ]
    vocab = modelo.construir_vocabulario(oraciones)
    assert vocab == ["estrella", "luna", "sol", FIN]
    assert INICIO not in vocab
    assert vocab[-1] == FIN


def test_validaciones_negativos():
    with pytest.raises(ValueError):
        modelo.probabilidad_mle(-1, 5)
    with pytest.raises(ValueError):
        modelo.probabilidad_laplace(-1, 5, 3)
    with pytest.raises(ValueError):
        modelo.probabilidad_laplace(1, -2, 3)


def test_laplace_distribucion_suma_uno():
    # Contexto "el" aparece 3 veces: ("el", "gato")=2, ("el", "can")=1, ("el", "</s>")=0
    vocab = ["can", "gato", FIN]
    conteos = [1, 2, 0]
    probs = [modelo.probabilidad_laplace(c, 3, len(vocab)) for c in conteos]
    assert sum(probs) == pytest.approx(1.0)