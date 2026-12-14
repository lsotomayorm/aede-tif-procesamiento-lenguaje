"""Tests de contrato del Integrante 4 (no modificar en las ramas)."""
import pytest

from markov_nlp import modelo
from markov_nlp.tipos import FIN, INICIO


def test_normalizar_minusculas_puntuacion_tildes():
    assert modelo.normalizar("¡El Niño, comió 2 panes!") == "el niño comió 2 panes"


def test_normalizar_espacios():
    assert modelo.normalizar("  Hola    MUNDO  ") == "hola mundo"


def test_tokenizar_agrega_marcadores():
    assert modelo.tokenizar("El gato duerme.") == [INICIO, "el", "gato", "duerme", FIN]


def test_tokenizar_vacia():
    assert modelo.tokenizar("¿?") == [INICIO, FIN]


def test_construir_vocabulario_ordenado_con_fin_al_final():
    oraciones = [[INICIO, "el", "gato", FIN], [INICIO, "el", "can", FIN]]
    assert modelo.construir_vocabulario(oraciones) == ["can", "el", "gato", FIN]


def test_probabilidad_mle():
    assert modelo.probabilidad_mle(2, 3) == pytest.approx(2 / 3)
    with pytest.raises(ValueError):
        modelo.probabilidad_mle(1, 0)


def test_probabilidad_laplace():
    assert modelo.probabilidad_laplace(2, 3, 8) == pytest.approx(3 / 11)
    assert modelo.probabilidad_laplace(0, 3, 8) == pytest.approx(1 / 11)
    assert modelo.probabilidad_laplace(0, 0, 4) == pytest.approx(1 / 4)
    with pytest.raises(ValueError):
        modelo.probabilidad_laplace(1, 1, 0)
