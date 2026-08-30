---
name: capturar-recuerdo
description: Entrevista al usuario y registra un acontecimiento cotidiano como ficha factual antes de escribir prosa. Usar para "documenta lo de hoy", notas sueltas, audios transcritos o recuerdos incompletos; no usar para adaptar una historia ya aprobada.
---

# Capturar Recuerdo

Skill open-source creada por socarrandin. **Licencia:** MIT.

## Objetivo

Producir `entries/YYYY-MM-DD-slug.md`: una fuente factual breve, humana y suficientemente concreta para escribir después sin rellenar vacíos.

## Entrevista mínima

Recoge solo lo que falte y pregunta una cosa por turno cuando sea conversación interactiva:

- cuándo y dónde ocurrió, con el nivel de precisión autorizado;
- quién estaba y cómo desea ser nombrado;
- qué cambió entre el inicio y el final;
- acciones, palabras recordadas y detalles sensoriales;
- emoción percibida por el narrador, sin atribuir mente ajena como hecho;
- por qué merece conservarse;
- límites: privado, compartible con la pareja o publicable.

No conviertas una omisión en ficción. Etiqueta `exacto`, `aproximado`, `inferido por el narrador` o `por confirmar` cuando corresponda.

## Contrato de ficha

```markdown
---
date: YYYY-MM-DD
participants: [identificadores narrativos]
privacy: private | couple | publishable
status: factual-draft | confirmed
---

# Título provisional
## En una frase
## Secuencia de hechos
## Palabras recordadas
## Detalles sensoriales
## Emoción y significado
## Incertidumbres
## Límites de uso
```

## Preflight

Relee la ficha y confirma: no hay diálogo inventado entre comillas; las emociones ajenas están atribuidas; las incertidumbres son visibles; el nivel de privacidad está definido. Pide aprobación factual antes de pasar a prosa.

**Feedback y soporte:** comunica problemas metodológicos al mantenedor; corrige directamente incumplimientos de esta skill.
