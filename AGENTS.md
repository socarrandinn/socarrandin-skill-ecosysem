# Instrucciones para mantener este framework

- Antes de crear o editar skills, usa `task-observer` y `skill-creator` si están disponibles.
- Trata cada carpeta `plugins/*-plugins` como una unidad de distribución independiente.
- Conserva la separación: orquestador para routing, skill especializada para ejecución.
- No dupliques una skill entre plugins; si aparece una capacidad transversal real, extráela a un plugin compartido.
- No modifiques copias desplegadas en otros repositorios: la fuente de verdad está aquí.
- Ejecuta `python tests/validate_framework.py` y el preflight propio de la skill antes de finalizar.
- No declares compatibilidad con un harness sin un manifiesto o una ruta de instalación comprobable.
