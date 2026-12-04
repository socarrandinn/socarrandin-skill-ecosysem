---
name: vida-en-historias
description: Orquesta la documentación narrativa de la vida cotidiana de una pareja y su adaptación a carruseles, manga o videos cortos. Usar cuando el usuario quiere contar algo vivido, continuar su archivo de recuerdos o no sabe qué fase ejecutar.
---

# Vida en Historias

Skill open-source creada por socarrandin para convertir memoria privada en narrativa reutilizable.

**Licencia:** MIT. Se permite usar, adaptar y redistribuir con el aviso de copyright.

## Resultado

Mantener una cadena trazable: `hechos → historia aprobada → guion visual`. La belleza literaria nunca autoriza inventar un recuerdo y la publicación nunca se presume consentida.

## Routing

1. Localiza el archivo indicado por el usuario. Si no existe, ofrece inicializarlo mediante `scripts/init_archive.py <ruta>` desde esta skill.
2. Para un recuerdo nuevo o datos incompletos, usa `capturar-recuerdo`.
3. Para transformar una ficha factual en relato, usa `redactar-memoria`.
4. Para derivar escenas de una historia aprobada, usa `adaptar-guion-visual`.
5. Guarda cada salida en la carpeta correspondiente y enlaza la fuente mediante rutas relativas.

## Privacidad y consentimiento

- Trata `materials/` y `entries/` como información privada, aunque estén accesibles localmente.
- No publiques, subas ni envíes materiales a servicios externos sin autorización explícita.
- Diferencia consentimiento para documentar, para transformar artísticamente y para publicar.
- Si una escena íntima involucra a otra persona, mantén el borrador privado hasta que el usuario confirme el alcance permitido.

## Preflight

Antes de cerrar, comprueba que la salida identifica su ficha fuente, distingue hechos de reconstrucciones, tiene destino explícito y no amplía el consentimiento registrado.

**Feedback y soporte:** comunica los problemas metodológicos al mantenedor del plugin antes de publicar el repositorio; corrige directamente los fallos de ejecución.
