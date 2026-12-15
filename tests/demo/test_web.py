"""Pruebas de la API de la demo web (sin levantar el servidor, salvo la última)."""
import json
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import pytest

from markov_nlp import web
from markov_nlp.tipos import FIN, INICIO


def test_modelo_por_defecto_usa_corpus_del_informe():
    r = web.api_modelo({"laplace": False})
    assert r["tam_v"] == 9 and r["vocabulario"][-1] == FIN
    assert r["matriz"]["el"]["gato"] == pytest.approx(0.5)


def test_predecir_top3_y_prefijo():
    r = web.api_predecir({"palabra": "El", "k": 3, "laplace": False})
    assert [s["palabra"] for s in r["sugerencias"]] == ["gato", "perro", "niño"]
    r = web.api_predecir({"palabra": "el", "k": 3, "prefijo": "p", "laplace": False})
    assert [s["palabra"] for s in r["sugerencias"]] == ["perro"]


def test_predecir_sin_palabra_usa_inicio():
    r = web.api_predecir({"palabra": "", "laplace": False})
    assert r["contexto"] == INICIO


def test_predecir_palabra_desconocida():
    with pytest.raises(ValueError):
        web.api_predecir({"palabra": "dinosaurio"})


def test_generar_con_u_del_informe():
    r = web.api_generar({"laplace": False, "aleatorios": [0.42, 0.58, 0.35, 0.77, 0.84, 0.83]})
    assert r["frase"] == "el niño mira el perro"
    assert r["probabilidad_conjunta"] == pytest.approx(1 / 36)
    assert all(abs(p["tramos"][-1]["hasta"] - 1) < 1e-9 for p in r["pasos"])


def test_generar_con_semilla_es_reproducible():
    a = web.api_generar({"semilla": 3})
    b = web.api_generar({"semilla": 3})
    assert a == b


def test_corpus_como_texto():
    r = web.api_modelo({"corpus": "Hola mundo\nHola amigo", "laplace": False})
    assert r["vocabulario"] == ["amigo", "hola", "mundo", FIN]


def test_servidor_http_responde():
    servidor = ThreadingHTTPServer(("127.0.0.1", 0), web.Manejador)
    hilo = threading.Thread(target=servidor.serve_forever, daemon=True)
    hilo.start()
    url = f"http://127.0.0.1:{servidor.server_address[1]}"
    try:
        assert b"<html" in urllib.request.urlopen(url + "/").read()
        peticion = urllib.request.Request(url + "/api/predecir", data=json.dumps({"palabra": "el"}).encode(),
                                          headers={"Content-Type": "application/json"})
        assert json.loads(urllib.request.urlopen(peticion).read())["sugerencias"]
        mala = urllib.request.Request(url + "/api/predecir", data=b'{"palabra": "xyz"}')
        with pytest.raises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(mala)
        assert error.value.code == 400
    finally:
        servidor.shutdown()
        servidor.server_close()
