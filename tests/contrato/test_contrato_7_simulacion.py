"""Tests de contrato del Integrante 7 (no modificar en las ramas)."""
import pytest

from markov_nlp import algoritmo, simulacion
from markov_nlp.tipos import FIN, INICIO, PasoGeneracion


def test_probabilidad_conjunta(modelo_mle):
    tokens = [INICIO, "el", "gato", "come", "carne", FIN]
    assert simulacion.probabilidad_conjunta(modelo_mle, tokens) == pytest.approx(1 / 6)


def test_probabilidad_conjunta_errores(modelo_mle):
    with pytest.raises(ValueError):
        simulacion.probabilidad_conjunta(modelo_mle, ["el", "gato"])
    with pytest.raises(ValueError):
        simulacion.probabilidad_conjunta(modelo_mle, [INICIO])


def test_traza_coincide_con_generar_frase(modelo_laplace):
    aleatorios = [0.1, 0.5, 0.9, 0.3, 0.7, 0.2, 0.6, 0.4, 0.8, 0.05] * 3
    traza = simulacion.traza_generacion(modelo_laplace, aleatorios)
    assert all(isinstance(p, PasoGeneracion) for p in traza)
    assert traza[0].contexto == INICIO
    frase = algoritmo.generar_frase(modelo_laplace, aleatorios=aleatorios)
    assert [INICIO] + [p.palabra for p in traza] == frase


def test_traza_probabilidades(modelo_mle):
    traza = simulacion.traza_generacion(modelo_mle, [0.0] * 5)
    assert traza[0] == PasoGeneracion(contexto=INICIO, u=0.0, palabra="el", probabilidad=1.0)
    assert traza[1].probabilidad == pytest.approx(2 / 3)


def test_reporte_autocompletado_menciona_sugerencias(modelo_laplace):
    texto = simulacion.reporte_autocompletado(modelo_laplace, "el", k=3)
    posiciones = [texto.index(p) for p in ("gato", "perro", "carne")]
    assert posiciones == sorted(posiciones)


def test_reporte_generacion(modelo_mle):
    texto = simulacion.reporte_generacion(modelo_mle, [0.0] * 5)
    assert "gato" in texto and "carne" in texto
