---
name: architecture-clone
description: Orquesta el análisis de arquitectura y la generación de convenciones cuando el usuario pide clonar, comprender, continuar o regenerar la arquitectura de un proyecto. Usa las skills especializadas para validar, analizar y generar; no usar para una revisión puntual de un solo archivo.
---

# Architecture Clone

## Resultado

Conducir el pipeline `validar → analizar → generar → validar` sin inventar convenciones ni perder continuidad entre sesiones.

## Routing

1. Determina el proyecto objetivo; usa el actual si el usuario no dio otra ruta y no hay ambigüedad.
2. Ejecuta `architecture-validate` antes de cada transición.
3. Si el reporte indica `DETENER`, muestra el bloqueo y no avanza.
4. Selecciona una única fase según el estado y los artefactos reales:
   - sin estado o sin resumen completo → `architecture-analyze`;
   - resumen completo y skill ausente o solicitada → `architecture-generate`;
   - estado `listo` → ofrece regenerar desde el resumen o reanalizar desde el código.
5. Si el usuario elige reanalizar, confirma el reinicio de la fase antes de cambiar `paso` a `analyze`.
6. Al terminar una fase, ejecuta su preflight y comunica artefactos, evidencia y siguiente transición.

## Límites

- Una fase especializada por vez; la validación es una compuerta, no una fase de producción paralela.
- Las convenciones deben proceder de código, configuración o pruebas observadas.
- Excluye dependencias y artefactos generados salvo que expliquen una decisión arquitectónica.
- No prometas activación automática del skill generado: indica su ruta y el mecanismo del harness.

## Preflight del orquestador

Antes de cerrar, comprueba que la fase elegida coincide tanto con `state.json` como con los archivos en disco, que no queda un `✗` bloqueante y que el usuario conoce el artefacto producido o la decisión pendiente.
