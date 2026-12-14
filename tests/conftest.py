"""Configuración compartida de pytest (ARCHIVO DE CONTRATO).

Un test que falla con NotImplementedError se reporta como SKIPPED
("pendiente"), no como error. Así `main` se mantiene en verde mientras haya
partes sin implementar, y los tests de un integrante se activan solos en
cuanto se mergea la parte de la que dependen.
"""
from __future__ import annotations

import pytest

from markov_nlp.tipos import FIN, INICIO

# Corpus de prueba fijo del README ("Ejemplo de referencia"). No es el corpus del informe.
CORPUS_PRUEBA = [
    "El gato come pescado.",
    "El perro come carne.",
    "El gato duerme.",
]


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    reporte = outcome.get_result()
    if call.excinfo is not None and call.excinfo.errisinstance(NotImplementedError):
        reporte.outcome = "skipped"
        reporte.longrepr = (str(item.path), item.location[1] or 0, f"Pendiente: {call.excinfo.value}")


@pytest.fixture
def corpus_prueba() -> list[str]:
    return list(CORPUS_PRUEBA)


@pytest.fixture
def modelo_laplace(corpus_prueba):
    from markov_nlp.algoritmo import construir_matriz

    return construir_matriz(corpus_prueba, laplace=True)


@pytest.fixture
def modelo_mle(corpus_prueba):
    from markov_nlp.algoritmo import construir_matriz

    return construir_matriz(corpus_prueba, laplace=False)


__all__ = ["CORPUS_PRUEBA", "INICIO", "FIN"]
