#!/usr/bin/env python3
"""Create a private, portable archive for the Vida en Historias plugin."""

from __future__ import annotations

import argparse
from pathlib import Path


FILES = {
    ".gitignore": """# Private identity and reference material
materials/personal/*
!materials/personal/README.md
materials/avatars/*
!materials/avatars/README.md
materials/places/*
!materials/places/README.md
""",
    "materials/personal/README.md": """# Datos personales privados

Crea aquí archivos Markdown separados para cada persona y para la relación.
Incluye solo información que ambos hayan aceptado documentar: nombre narrativo,
pronombres, rasgos estables, gestos, gustos, límites y temas que no deben publicarse.
No guardes contraseñas, documentos oficiales, direcciones exactas ni datos financieros.
""",
    "materials/avatars/README.md": """# Avatares privados

Añade imágenes autorizadas de referencia. Para cada imagen anota fecha aproximada,
persona, rasgos visuales relevantes y si puede usarse solo en privado o también al publicar.
""",
    "materials/places/README.md": """# Lugares privados

Documenta ambientes recurrentes sin direcciones exactas: aspecto, luz, sonidos,
objetos y recuerdos asociados. Indica si el nombre real debe anonimizarse.
""",
    "materials/style/voice.md": """# Voz narrativa

- Persona narrativa preferida:
- Tono:
- Nivel de intimidad:
- Humor:
- Palabras o clichés a evitar:
- Autores u obras de referencia:
""",
    "materials/style/visual.md": """# Identidad visual

- Estilo de avatar:
- Paleta:
- Vestuario habitual:
- Estilo de manga o ilustración:
- Formato de carrusel preferido:
- Ritmo y encuadre de video:
""",
    "entries/README.md": "# Recuerdos factuales\n\nUna ficha fechada por acontecimiento.\n",
    "stories/README.md": "# Historias\n\nRelatos derivados de fichas factuales.\n",
    "scripts/carousels/README.md": "# Carruseles\n\nGuiones de slides derivados de historias aprobadas.\n",
    "scripts/manga/README.md": "# Manga\n\nGuiones de páginas y viñetas derivados de historias aprobadas.\n",
    "scripts/short-videos/README.md": "# Videos cortos\n\nGuiones temporizados derivados de historias aprobadas.\n",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="destination directory for the private archive")
    args = parser.parse_args()
    root = args.root.expanduser().resolve()

    created = 0
    preserved = 0
    for relative, content in FILES.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            preserved += 1
            continue
        path.write_text(content, encoding="utf-8")
        created += 1

    print(f"OK: archive={root} created={created} preserved={preserved}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
