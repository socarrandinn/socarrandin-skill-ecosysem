# Plugins

Esta carpeta contiene las unidades instalables del marketplace. Cada subcarpeta debe ser autónoma y conservar, como mínimo:

```text
<plugin>/
├── .codex-plugin/plugin.json
├── skills/
│   └── <skill>/SKILL.md
├── tests/SCENARIOS.md       # cuando existan reglas de comportamiento
├── README.md
└── LICENSE
```

El nombre de la carpeta debe coincidir con `name` en `.codex-plugin/plugin.json`. Las rutas publicadas se registran en `../.agents/plugins/marketplace.json` y se verifican con `python ../tests/validate_framework.py` desde esta carpeta, o `python tests/validate_framework.py` desde la raíz.

No coloques aquí estado de usuario, resultados generados ni copias desplegadas de skills.
