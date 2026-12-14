"""Tests de contrato del Integrante 5 (no modificar en las ramas).

Usan el corpus de prueba de conftest.py. Valores esperados en el README,
sección "Ejemplo de referencia".
"""
import pytest

from markov_nlp import algoritmo
from markov_nlp.tipos import FIN, INICIO, ModeloBigramas

PALABRAS = ["carne", "come", "duerme", "el", "gato", "perro", "pescado"]


def test_estructura_del_modelo(modelo_laplace):
    m = modelo_laplace
    assert isinstance(m, ModeloBigramas)
    assert m.vocabulario == PALABRAS + [FIN]
    assert m.contextos == [INICIO] + PALABRAS
    assert m.laplace is True


def test_conteos(modelo_laplace):
    m = modelo_laplace
    assert m.conteo_bigramas[INICIO] == {"el": 3}
    assert m.conteo_bigramas["el"] == {"gato": 2, "perro": 1}
    assert m.conteo_contexto["el"] == 3
    assert m.conteo_contexto[INICIO] == 3
    assert m.conteo_bigramas["duerme"] == {FIN: 1}
    assert set(m.conteo_contexto) == set(m.contextos)


def test_matriz_densa_y_filas_suman_uno(modelo_laplace, modelo_mle):
    for m in (modelo_laplace, modelo_mle):
        assert set(m.matriz) == set(m.contextos)
        for fila in m.matriz.values():
            assert set(fila) == set(m.vocabulario)
            assert sum(fila.values()) == pytest.approx(1.0, abs=1e-9)


def test_valores_laplace_y_mle(modelo_laplace, modelo_mle):
    assert modelo_laplace.matriz["el"]["gato"] == pytest.approx(3 / 11)
    assert modelo_laplace.matriz["el"]["come"] == pytest.approx(1 / 11)
    assert modelo_mle.matriz["el"]["gato"] == pytest.approx(2 / 3)
    assert modelo_mle.matriz["el"]["come"] == 0
    assert modelo_mle.laplace is False


def test_corpus_vacio_lanza_error():
    with pytest.raises(ValueError):
        algoritmo.construir_matriz(["", "¿?"])


def test_top_k_laplace(modelo_laplace):
    r = algoritmo.predecir_siguiente_palabra(modelo_laplace, "El", k=3)
    assert [p for p, _ in r] == ["gato", "perro", "carne"]
    assert [x for _, x in r] == pytest.approx([3 / 11, 2 / 11, 1 / 11])


def test_top_k_mle_omite_ceros(modelo_mle):
    r = algoritmo.predecir_siguiente_palabra(modelo_mle, "el", k=3)
    assert [p for p, _ in r] == ["gato", "perro"]


def test_top_k_nunca_sugiere_fin(modelo_mle):
    assert algoritmo.predecir_siguiente_palabra(modelo_mle, "duerme", k=3) == []


def test_top_k_errores(modelo_laplace):
    with pytest.raises(ValueError):
        algoritmo.predecir_siguiente_palabra(modelo_laplace, "el", k=0)
    with pytest.raises(ValueError):
        algoritmo.predecir_siguiente_palabra(modelo_laplace, "dinosaurio", k=3)


def test_muestreo_ruleta(modelo_laplace):
    # Fila "el" con Laplace, en orden del vocabulario: 1,1,1,1,3,2,1,1 (/11)
    assert algoritmo.muestrear_siguiente_palabra(modelo_laplace, "el", 0.0) == "carne"
    assert algoritmo.muestrear_siguiente_palabra(modelo_laplace, "el", 0.5) == "gato"
    assert algoritmo.muestrear_siguiente_palabra(modelo_laplace, "el", 0.99) == FIN
    assert algoritmo.muestrear_siguiente_palabra(modelo_laplace, INICIO, 0.0) == "carne"
    with pytest.raises(ValueError):
        algoritmo.muestrear_siguiente_palabra(modelo_laplace, "el", 1.0)


def test_generar_frase_determinista(modelo_mle):
    frase = algoritmo.generar_frase(modelo_mle, aleatorios=[0.0] * 5)
    assert frase == [INICIO, "el", "gato", "come", "carne", FIN]


def test_generar_frase_max_palabras(modelo_laplace):
    frase = algoritmo.generar_frase(modelo_laplace, semilla=7, max_palabras=3)
    palabras = [t for t in frase if t not in (INICIO, FIN)]
    assert frase[0] == INICIO
    assert len(palabras) <= 3


def test_generar_frase_semilla_reproducible(modelo_laplace):
    a = algoritmo.generar_frase(modelo_laplace, semilla=42)
    b = algoritmo.generar_frase(modelo_laplace, semilla=42)
    assert a == b


def test_generar_frase_aleatorios_insuficientes(modelo_mle):
    with pytest.raises(ValueError):
        algoritmo.generar_frase(modelo_mle, aleatorios=[0.0, 0.0])
