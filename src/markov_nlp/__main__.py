"""Demo para la exposición.

    python -m markov_nlp          # demo en consola con el corpus del informe
    python -m markov_nlp web      # abre la aplicación web en http://127.0.0.1:8000

Dueño: Integrante 7. Imprime las tablas del Integrante 6 y las simulaciones
del Integrante 7 sobre el corpus de ejemplo.
"""
from __future__ import annotations

import sys

# Números u del informe (sección 7): reproducen "el niño mira el perro" con MLE.
U_INFORME = [0.42, 0.58, 0.35, 0.77, 0.84, 0.83]


def main(argv: list[str] | None = None) -> None:
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "web":
        from markov_nlp import web

        puerto = int(argv[1]) if len(argv) > 1 else 8000
        web.servir(puerto=puerto)
        return

    from markov_nlp import ejemplo, simulacion

    try:
        modelo = ejemplo.construir_ejemplo(laplace=False)
        print("## Corpus\n")
        for i, oracion in enumerate(ejemplo.corpus_ejemplo(), start=1):
            print(f"{i}. {oracion}")
        print("\n## Conteos C(a, b)\n")
        print(ejemplo.tabla_conteos(modelo))
        print("\n## Matriz de transición (MLE)\n")
        print(ejemplo.tabla_matriz(modelo))
        print("\n## Matriz de transición (Laplace)\n")
        print(ejemplo.tabla_matriz(ejemplo.construir_ejemplo(laplace=True)))
        print("\n## Autocompletado tras 'el'\n")
        print(simulacion.reporte_autocompletado(modelo, "el", k=3))
        print("\n## Generación con u fijos\n")
        print(simulacion.reporte_generacion(modelo, U_INFORME))
    except NotImplementedError as pendiente:
        print(f"Aún falta implementar: {pendiente}")


if __name__ == "__main__":
    main()
