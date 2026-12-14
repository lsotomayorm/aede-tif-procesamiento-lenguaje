"""Tests de contrato del Integrante 6 (no modificar en las ramas)."""
from markov_nlp import ejemplo


def test_corpus_tiene_4_oraciones():
    corpus = ejemplo.corpus_ejemplo()
    assert len(corpus) == 4
    assert all(isinstance(o, str) and o.strip() for o in corpus)


def test_el_tiene_al_menos_3_sucesores():
    m = ejemplo.construir_ejemplo(laplace=False)
    assert "el" in m.contextos
    assert len(m.conteo_bigramas.get("el", {})) >= 3


def test_construir_ejemplo_respeta_laplace():
    assert ejemplo.construir_ejemplo(laplace=True).laplace is True
    assert ejemplo.construir_ejemplo(laplace=False).laplace is False


def test_tablas_markdown():
    m = ejemplo.construir_ejemplo(laplace=True)
    for tabla in (ejemplo.tabla_conteos(m), ejemplo.tabla_matriz(m)):
        lineas = tabla.strip().splitlines()
        assert len(lineas) == len(m.contextos) + 2
        assert all(linea.startswith("|") for linea in lineas)


def test_grafo_dot():
    m = ejemplo.construir_ejemplo(laplace=False)
    dot = ejemplo.grafo_dot(m)
    assert dot.lstrip().startswith("digraph")
    assert '"el" ->' in dot
    arcos = sum(len(f) for f in m.conteo_bigramas.values())
    assert dot.count("->") == arcos
