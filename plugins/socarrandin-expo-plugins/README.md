# Socarrandin Expo

Plugin para implementar aplicaciones React Native y Expo con los packages `@socarrandin/*`, usando imports, providers y patrones verificados contra el monorepo `socarrandin-expo-ecosystem`.

## Uso

El orquestador `socarrandin-expo` selecciona sólo las skills necesarias para tareas amplias o multiárea. Cuando la petición ya identifica un dominio concreto, la skill especializada puede activarse directamente.

| Skill | Área |
| --- | --- |
| `socarrandin-expo` | Routing de tareas amplias y pantallas completas |
| `socarrandin-forms` | Forms y validación con React Hook Form y Zod |
| `socarrandin-upload` | Imágenes, grid, crop y picker |
| `socarrandin-api` | API, autenticación, sesión y query cache |
| `socarrandin-ui` | Componentes y primitivas visuales |
| `socarrandin-theme` | Tema, colores y presentación de errores |
| `socarrandin-i18n` | Traducciones y persistencia de idioma |
| `socarrandin-utils` | Helpers, estilos y tipos comunes |
| `socarrandin-sync` | Revalidación de skills contra los packages |

## Verificación

Cada convención debe poder trazarse a `packages/*/src/`. Después de cambios relevantes, ejecuta los escenarios documentados en `tests/SCENARIOS.md` y el preflight general del repositorio.

## Licencia

MIT.
