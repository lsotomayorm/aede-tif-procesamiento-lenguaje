"""Une las secciones de docs/ en un solo informe:  python scripts/unir_informe.py

Genera build/informe.md. Si pandoc está instalado, también build/informe.docx.
ARCHIVO DE CONTRATO: el orden de las secciones se define aquí.
"""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SECCIONES = [
    "00_portada_indice.md",
    "01_introduccion.md",
    "02_justificacion.md",
    "03_fundamentos.md",
    "04_modelamiento.md",
    "05_algoritmo.md",
    "06_ejemplo_entrenamiento.md",
    "07_ejemplo_prediccion.md",
    "08_conclusiones.md",
    "99_referencias.md",
]


def main() -> None:
    salida = RAIZ / "build"
    salida.mkdir(exist_ok=True)
    partes = []
    for nombre in SECCIONES:
        ruta = RAIZ / "docs" / nombre
        partes.append(ruta.read_text(encoding="utf-8").strip())
    informe = salida / "informe.md"
    informe.write_text("\n\n\\newpage\n\n".join(partes) + "\n", encoding="utf-8")
    print(f"Generado: {informe}")
    if shutil.which("pandoc"):
        docx = salida / "informe.docx"
        subprocess.run(
            ["pandoc", str(informe), "-o", str(docx), "--resource-path", str(RAIZ / "docs")],
            check=True,
        )
        print(f"Generado: {docx}")
    else:
        print("pandoc no está instalado: solo se generó el .md")


if __name__ == "__main__":
    main()
