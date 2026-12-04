# Socarrandin Skills Ecosystem

Colección de plugins reutilizables para ChatGPT y Codex. Cada plugin agrupa una skill orquestadora y skills especializadas, de modo que el agente carga sólo el flujo necesario para cada tarea.

## Plugins disponibles

| Plugin | Orquestador | Propósito |
| --- | --- | --- |
| `socarrandin-expo-plugins` | `socarrandin-expo` | Implementar aplicaciones Expo con los paquetes `@socarrandin/*`. |
| `architecture-clone-plugins` | `architecture-clone` | Analizar una codebase y convertir sus patrones en convenciones reutilizables. |
| `ebook-studio-plugins` | `ebook-studio` | Crear ebooks mediante un pipeline editorial reanudable. |
| `vida-en-historias-plugins` | `vida-en-historias` | Transformar recuerdos reales en relatos y guiones visuales sin inventar hechos. |

Cada carpeta bajo `plugins/` es una unidad de distribución independiente. El marketplace de la raíz permite descubrir e instalar cualquiera de ellas sin copiar skills manualmente.

## Instalar desde GitHub

Registra este repositorio como marketplace:

```powershell
codex plugin marketplace add socarrandinn/socarrandin-skill-ecosysem
```

Comprueba que Codex reconoce el catálogo:

```powershell
codex plugin marketplace list
```

Instala sólo los plugins que necesites:

```powershell
codex plugin add socarrandin-expo-plugins@socarrandin-skills
codex plugin add architecture-clone-plugins@socarrandin-skills
codex plugin add ebook-studio-plugins@socarrandin-skills
codex plugin add vida-en-historias-plugins@socarrandin-skills
```

Inicia una conversación nueva después de instalar para que Codex cargue las nuevas skills.

## Desarrollo local

Clona el repositorio y registra su raíz como marketplace local:

```powershell
git clone https://github.com/socarrandinn/socarrandin-skill-ecosysem.git
cd socarrandin-skill-ecosysem
codex plugin marketplace add .
```

Cuando cambie el repositorio remoto, actualiza el catálogo instalado:

```powershell
codex plugin marketplace upgrade socarrandin-skills
```

Durante desarrollo local, vuelve a instalar el plugin modificado y abre una conversación nueva:

```powershell
codex plugin add <plugin>@socarrandin-skills
```

## Arquitectura

```text
.
├── .agents/plugins/marketplace.json  # catálogo instalable
├── plugins/                          # unidades distribuibles
│   ├── architecture-clone-plugins/
│   ├── ebook-studio-plugins/
│   ├── socarrandin-expo-plugins/
│   └── vida-en-historias-plugins/
├── docs/                             # diseño y decisiones históricas
├── tests/                            # validación transversal
├── AGENTS.md                         # reglas para agentes mantenedores
└── README.md                         # entrada para usuarios y contribuidores
```

Flujo de ejecución interno de un plugin:

```text
petición del usuario
        ↓
skill orquestadora (selecciona el flujo)
        ↓
skill especializada (ejecuta una responsabilidad)
        ↓
preflight / escenarios (demuestran el resultado)
```

- El catálogo vive en `.agents/plugins/marketplace.json`.
- Cada plugin declara `plugins/<plugin>/.codex-plugin/plugin.json` y descubre sus skills desde `./skills/`.
- Cada skill vive en `plugins/<plugin>/skills/<nombre>/SKILL.md` y tiene `name` y `description` discriminantes.
- Los orquestadores enrutan; las skills especializadas ejecutan.
- El estado persistente pertenece al proyecto del usuario, nunca al plugin instalado.
- Los scripts deterministas viven junto a la skill que los utiliza y usan rutas relativas.

## Validación

Ejecuta el preflight general desde la raíz:

```powershell
python tests/validate_framework.py
```

El preflight comprueba el marketplace, los manifiestos, los nombres únicos, el frontmatter, los recursos relativos y la presencia de cada orquestador. Los escenarios de comportamiento específicos están en `plugins/*/tests/SCENARIOS.md`.

## Compatibilidad

La ruta de instalación comprobable de este repositorio es el marketplace de plugins de Codex. Los manifiestos siguen el formato `.codex-plugin/plugin.json`; no se declara compatibilidad automática con otros harnesses. En entornos que implementen el estándar abierto de Agent Skills, cada carpeta `skills/<nombre>` puede evaluarse de forma independiente según las reglas de ese entorno.

## Licencia

Cada plugin conserva la licencia incluida en su propia carpeta. El framework está inspirado en la separación entre descubrimiento, orquestación, ejecución y verificación popularizada por [obra/superpowers](https://github.com/obra/superpowers).
