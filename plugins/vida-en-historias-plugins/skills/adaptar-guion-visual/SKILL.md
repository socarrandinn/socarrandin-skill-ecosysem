---
name: adaptar-guion-visual
description: Adapta una memoria aprobada a escenas listas para carrusel, manga o video corto. Usar cuando se pide storyboard, slides, viñetas, planos, narración o guion audiovisual; no usar para inventar la historia base.
---

# Adaptar Guion Visual

Skill open-source creada por socarrandin. **Licencia:** MIT.

## Entrada y principio

Parte de una historia con `status: approved`. La adaptación puede comprimir, reordenar o visualizar, pero debe marcar cualquier dramatización nueva y no puede cambiar el sentido del recuerdo.

Antes de escribir, consulta `materials/style/visual.md` y las referencias autorizadas de avatares y lugares. Describe rasgos útiles para continuidad; nunca incrustes datos personales innecesarios en prompts destinados a servicios externos.

## Unidad de escena

Cada escena debe declarar:

- propósito narrativo;
- lugar y momento;
- personajes y continuidad visual;
- acción física observable;
- encuadre o composición;
- texto en pantalla, diálogo o voz en off;
- transición y duración cuando aplique;
- fuente factual o marca `dramatización`.

## Carrusel

Usa entre 5 y 10 slides salvo petición distinta. Slide 1 abre una tensión o imagen; las centrales progresan una sola idea por slide; la última entrega el eco emocional. Devuelve tabla `slide | visual | texto | continuidad` y caption opcional separado.

## Manga

Organiza por páginas y viñetas. Controla dirección de lectura, tamaño relativo, acción entre paneles, globos y silencios. Devuelve `página | viñeta | plano | acción | texto/SFX | referencia visual`.

## Video corto

Define duración objetivo antes de escribir. Devuelve `tiempo | imagen/plano | acción | audio/VO | texto | transición`. Abre con una imagen o frase honesta derivada del recuerdo; no agregues llamadas comerciales salvo solicitud explícita.

## Preflight visual

Comprueba continuidad de avatares, vestuario, lugares y objetos; que cada escena avance; que el texto sea legible para el formato; que la suma temporal sea plausible; y que toda dramatización esté señalada. Guarda el guion en la carpeta específica del archivo.

**Feedback y soporte:** comunica problemas metodológicos al mantenedor; corrige directamente incumplimientos de esta skill.
