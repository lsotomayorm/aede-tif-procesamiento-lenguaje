"""API HTTP y aplicación web para la demostración.

    python -m markov_nlp web            # http://127.0.0.1:8000
    python -m markov_nlp web 8080       # otro puerto

Solo usa la biblioteca estándar (http.server + json), igual que el resto del
proyecto, así que no hay nada que instalar. La API es "sin estado": cada
petición trae el corpus y el modelo se vuelve a entrenar (con corpus pequeños
tarda microsegundos), así no hay que guardar nada en el servidor.

Endpoints (todos reciben y devuelven JSON):
  GET  /api/ejemplo   -> corpus del informe
  POST /api/modelo    {corpus, laplace}                      -> V, contextos, conteos y matriz
  POST /api/predecir  {corpus, laplace, palabra, k, prefijo} -> Top-k (filtrado por prefijo)
  POST /api/generar   {corpus, laplace, aleatorios | semilla, max_palabras}
                                                             -> traza paso a paso y P conjunta
"""
from __future__ import annotations

import json
import random
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from markov_nlp import algoritmo, ejemplo, simulacion
from markov_nlp import modelo as m4
from markov_nlp.tipos import FIN, INICIO, ModeloBigramas

PAGINA = Path(__file__).with_name("static") / "index.html"
MAX_CUERPO = 1_000_000  # 1 MB: evita que una petición enorme cuelgue la demo


# ---------------------------------------------------------------------------
# Lógica de la API (funciones puras: fáciles de probar sin levantar el servidor)
# ---------------------------------------------------------------------------

def _entrenar(datos: dict) -> ModeloBigramas:
    corpus = datos.get("corpus") or ejemplo.corpus_ejemplo()
    if isinstance(corpus, str):
        corpus = corpus.splitlines()
    if not isinstance(corpus, list) or not all(isinstance(o, str) for o in corpus):
        raise ValueError("'corpus' debe ser una lista de oraciones o un texto con una oración por línea.")
    return algoritmo.construir_matriz(corpus, laplace=bool(datos.get("laplace", True)))


def api_modelo(datos: dict) -> dict:
    m = _entrenar(datos)
    return {
        "vocabulario": m.vocabulario,
        "contextos": m.contextos,
        "conteo_bigramas": m.conteo_bigramas,
        "conteo_contexto": m.conteo_contexto,
        "matriz": m.matriz,
        "laplace": m.laplace,
        "tam_v": len(m.vocabulario),
        "tokens": sum(m.conteo_contexto.values()),
    }


def api_predecir(datos: dict) -> dict:
    m = _entrenar(datos)
    palabra = datos.get("palabra") or INICIO
    k = int(datos.get("k", 3))
    prefijo = m4.normalizar(datos.get("prefijo") or "")
    # Se piden todos los candidatos y luego se filtra por lo que el usuario ya tecleó.
    todos = algoritmo.predecir_siguiente_palabra(m, palabra, k=len(m.vocabulario))
    filtrados = [(b, p) for b, p in todos if b.startswith(prefijo)]
    contexto = palabra if palabra == INICIO else m4.normalizar(palabra)
    return {
        "contexto": contexto,
        "conteo_contexto": m.conteo_contexto[contexto],
        "prefijo": prefijo,
        "tam_v": len(m.vocabulario),
        "sugerencias": [
            {"palabra": b, "probabilidad": p, "conteo": m.conteo_bigramas[contexto].get(b, 0)}
            for b, p in filtrados[:k]
        ],
    }


def api_generar(datos: dict) -> dict:
    m = _entrenar(datos)
    max_palabras = int(datos.get("max_palabras", 20))
    aleatorios = datos.get("aleatorios")
    if aleatorios:
        aleatorios = [float(u) for u in aleatorios]
    else:
        # Con semilla: se generan los u aquí para poder mostrarlos en la traza.
        rng = random.Random(datos.get("semilla"))
        aleatorios = [rng.random() for _ in range(max_palabras + 1)]
    traza = simulacion.traza_generacion(m, aleatorios, max_palabras=max_palabras)
    tokens = [INICIO] + [p.palabra for p in traza]
    pasos = []
    for p in traza:
        fila = m.matriz[p.contexto]
        tramos, acum = [], 0.0
        for b in m.vocabulario:  # tramos de la ruleta en el orden de V
            if fila[b] > 0:
                tramos.append({"palabra": b, "desde": acum, "hasta": acum + fila[b]})
                acum += fila[b]
        pasos.append({"contexto": p.contexto, "u": p.u, "palabra": p.palabra,
                      "probabilidad": p.probabilidad, "tramos": tramos})
    return {
        "tokens": tokens,
        "frase": " ".join(t for t in tokens if t not in (INICIO, FIN)),
        "termino_en_fin": tokens[-1] == FIN,
        "probabilidad_conjunta": simulacion.probabilidad_conjunta(m, tokens),
        "pasos": pasos,
    }


RUTAS_POST = {"/api/modelo": api_modelo, "/api/predecir": api_predecir, "/api/generar": api_generar}


# ---------------------------------------------------------------------------
# Servidor HTTP
# ---------------------------------------------------------------------------

class Manejador(BaseHTTPRequestHandler):
    def _responder(self, estado: int, cuerpo: bytes, tipo: str) -> None:
        self.send_response(estado)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def _json(self, estado: int, datos: dict) -> None:
        self._responder(estado, json.dumps(datos, ensure_ascii=False).encode("utf-8"),
                        "application/json; charset=utf-8")

    def do_GET(self) -> None:  # noqa: N802 (nombre impuesto por http.server)
        if self.path in ("/", "/index.html"):
            self._responder(200, PAGINA.read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/ejemplo":
            self._json(200, {"corpus": ejemplo.corpus_ejemplo()})
        else:
            self._json(404, {"error": "Ruta no encontrada."})

    def do_POST(self) -> None:  # noqa: N802
        funcion = RUTAS_POST.get(self.path)
        if funcion is None:
            self._json(404, {"error": "Ruta no encontrada."})
            return
        try:
            largo = int(self.headers.get("Content-Length", 0))
            if largo > MAX_CUERPO:
                raise ValueError("La petición es demasiado grande.")
            datos = json.loads(self.rfile.read(largo) or b"{}")
            if not isinstance(datos, dict):
                raise ValueError("Se esperaba un objeto JSON.")
            self._json(200, funcion(datos))
        except (ValueError, TypeError) as error:  # json.JSONDecodeError es ValueError
            self._json(400, {"error": str(error)})

    def log_message(self, formato: str, *args) -> None:
        pass  # consola limpia durante la exposición


def servir(host: str = "127.0.0.1", puerto: int = 8000, abrir_navegador: bool = True) -> None:
    servidor = ThreadingHTTPServer((host, puerto), Manejador)
    url = f"http://{host}:{puerto}"
    print(f"Demo de cadenas de Markov en {url}  (Ctrl+C para salir)")
    if abrir_navegador:
        webbrowser.open(url)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
    finally:
        servidor.server_close()
