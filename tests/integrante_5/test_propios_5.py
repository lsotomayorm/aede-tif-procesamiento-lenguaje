"""Pruebas adicionales del Integrante 5 (algoritmo)."""
import pytest

from markov_nlp import algoritmo
from markov_nlp.tipos import FIN, INICIO


def test_ignora_oraciones_vacias():
    a = algoritmo.construir_matriz(["El gato come.", "", "¿?"], laplace=False)
    b = algoritmo.construir_matriz(["El gato come."], laplace=False)
    assert a == b


def test_conteo_contexto_es_suma_de_fila(modelo_laplace):
    for a in modelo_laplace.contextos:
        assert modelo_laplace.conteo_contexto[a] == sum(modelo_laplace.conteo_bigramas[a].values())


def test_laplace_sin_ceros(modelo_laplace):
    assert all(p > 0 for fila in modelo_laplace.matriz.values() for p in fila.values())


def test_inicio_no_se_normaliza(modelo_mle):
    assert algoritmo.predecir_siguiente_palabra(modelo_mle, INICIO, k=1) == [("el", 1.0)]


def test_top_k_mayor_que_candidatos(modelo_laplace):
    r = algoritmo.predecir_siguiente_palabra(modelo_laplace, "el", k=100)
    assert len(r) == len(modelo_laplace.vocabulario) - 1  # todos menos FIN
    assert FIN not in [p for p, _ in r]


def test_ruleta_recorre_toda_la_fila(modelo_laplace):
    # Con u en los bordes de cada tramo de la fila "el" (pesos 1,1,1,1,3,2,1,1 /11)
    esperados = ["carne", "come", "duerme", "el", "gato", "gato", "gato", "perro", "perro", "pescado", FIN]
    obtenidos = [algoritmo.muestrear_siguiente_palabra(modelo_laplace, "el", (i + 0.5) / 11) for i in range(11)]
    assert obtenidos == esperados


def test_u_negativo(modelo_mle):
    with pytest.raises(ValueError):
        algoritmo.muestrear_siguiente_palabra(modelo_mle, "el", -0.1)


def test_generar_frase_termina_en_fin_o_max(modelo_laplace):
    for semilla in range(30):
        frase = algoritmo.generar_frase(modelo_laplace, semilla=semilla, max_palabras=5)
        palabras = [t for t in frase if t not in (INICIO, FIN)]
        assert frase[-1] == FIN or len(palabras) == 5


def test_max_palabras_invalido(modelo_mle):
    with pytest.raises(ValueError):
        algoritmo.generar_frase(modelo_mle, semilla=1, max_palabras=0)
