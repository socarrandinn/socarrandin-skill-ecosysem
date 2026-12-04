# Vida en Historias

Plugin editorial para conservar la vida cotidiana de una pareja y convertir recuerdos reales en relatos y guiones visuales.

## Flujo

```text
recuerdo bruto → ficha factual → memoria narrativa → guion por escenas
                                                ├─ carrusel
                                                ├─ manga
                                                └─ video corto
```

## Archivo privado

Los datos personales no se guardan dentro del plugin. Inicializa un archivo de trabajo independiente:

```powershell
python plugins/vida-en-historias-plugins/skills/vida-en-historias/scripts/init_archive.py ./mi-vida-en-historias
```

Esto crea:

- `materials/personal/`: perfiles, preferencias, límites y consentimiento.
- `materials/avatars/`: imágenes de referencia de personajes.
- `materials/places/`: lugares recurrentes.
- `materials/style/`: voz, referentes y decisiones visuales.
- `entries/`: recuerdos factuales fechados.
- `stories/`: relatos terminados.
- `scripts/carousels/`, `scripts/manga/`, `scripts/short-videos/`: adaptaciones.

El inicializador añade reglas `.gitignore` para que materiales personales y avatares no se publiquen por accidente. Si quieres respaldarlos, usa almacenamiento privado y cifrado.

## Skills

| Skill | Uso |
|---|---|
| `vida-en-historias` | Decide la fase y conserva continuidad |
| `capturar-recuerdo` | Entrevista breve y ficha factual |
| `redactar-memoria` | Relato literario fiel a los hechos |
| `adaptar-guion-visual` | Escenas para carrusel, manga o video corto |

## Skills externas opcionales

- [`creative-writing-craft`](https://www.skills.sh/haowjy/creative-writing-skills/creative-writing-craft): análisis avanzado de prosa y construcción de escenas. Instalar con `npx skills add https://github.com/haowjy/creative-writing-skills --skill creative-writing-craft`.
- [`text-storyboard`](https://www.skills.sh/chunpu/agent-skills/text-storyboard): desglose visual detallado. Instalar con `npx skills add https://github.com/chunpu/agent-skills --skill text-storyboard`.
- [`caption-writer-sms`](https://www.skills.sh/blacktwist/social-media-skills/caption-writer-sms): caption final para publicación. Instalar con `npx skills add https://github.com/blacktwist/social-media-skills --skill caption-writer-sms`.

No son dependencias obligatorias del plugin.
