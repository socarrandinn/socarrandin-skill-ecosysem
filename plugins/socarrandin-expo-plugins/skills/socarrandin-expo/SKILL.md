---
name: socarrandin-expo
description: Orquesta tareas amplias o multiárea con packages @socarrandin en React Native y Expo, seleccionando skills de UI, forms, upload, API, theme, i18n o utils. Usar para pantallas completas, integración del ecosistema o peticiones ambiguas; usar directamente una skill especializada cuando el área ya es inequívoca.
---

# Socarrandin Expo

## Resultado

Aplicar los packages `@socarrandin/*` existentes sin inventar imports, props o primitivas paralelas.

## Routing

Selecciona solo las skills necesarias para la petición:

- controles, layout o superficies → `socarrandin-ui`;
- campos y validación → `socarrandin-forms`;
- imágenes, documentos o crop → `socarrandin-upload`;
- HTTP, autenticación, sesión o cache → `socarrandin-api`;
- colores, modo o presentación de errores → `socarrandin-theme`;
- traducciones o locale → `socarrandin-i18n`;
- helpers, estilos o tipos comunes → `socarrandin-utils`;
- mantenimiento o despliegue de skills → `socarrandin-sync`.

Para una pantalla multiárea, carga primero la base de UI y después las skills de dominio que cambien decisiones. No cargues áreas no implicadas.

## Reglas

- Verifica exports y firmas contra `packages/*/src/` cuando el código local esté disponible.
- Compón extensiones desde primitivas del ecosistema cuando no exista un componente completo.
- Expón claramente cualquier hueco del package antes de introducir una dependencia o abstracción nueva.
- La fuente de verdad de estas skills es este plugin; las copias desplegadas se actualizan con `socarrandin-sync`.

## Preflight del orquestador

Antes de terminar, comprueba que cada control, llamada, traducción y token procede del package adecuado; que los providers requeridos están presentes; y que ejecutaste la verificación indicada por cada skill especializada utilizada.
