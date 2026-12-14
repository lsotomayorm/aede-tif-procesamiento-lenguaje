"""Demo para la exposición:  python -m markov_nlp

Dueño: Integrante 7. Imprime las tablas del Integrante 6 y las simulaciones
del Integrante 7 sobre el corpus de ejemplo.
"""
from __future__ import annotations


def main() -> None:
    from markov_nlp import ejemplo, simulacion

    try:
        modelo = ejemplo.construir_ejemplo(laplace=False)
        print("## Conteos\n")
        print(ejemplo.tabla_conteos(modelo))
        print("\n## Matriz de transición (MLE)\n")
        print(ejemplo.tabla_matriz(modelo))
        print("\n## Autocompletado tras 'el'\n")
        print(simulacion.reporte_autocompletado(modelo, "el", k=3))
        print("\n## Generación\n")
        print(simulacion.reporte_generacion(modelo, [0.1, 0.5, 0.9, 0.3, 0.7, 0.2, 0.6, 0.4]))
    except NotImplementedError as pendiente:
        print(f"Aún falta implementar: {pendiente}")


if __name__ == "__main__":
    main()
