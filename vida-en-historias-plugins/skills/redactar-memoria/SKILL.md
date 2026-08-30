---
name: redactar-memoria
description: Convierte una ficha factual confirmada en una historia personal con voz profesional, escenas, ritmo y emoción contenida. Usar para redactar o pulir memorias de pareja; no usar si todavía faltan hechos básicos o consentimiento.
---

# Redactar Memoria

Skill open-source creada por socarrandin. **Licencia:** MIT.

## Objetivo

Crear `stories/YYYY-MM-DD-slug.md`, una pieza que se sostiene como relato y permanece fiel a su ficha fuente.

## Método narrativo

1. Encuentra el corazón del recuerdo: el cambio emocional, contraste o gesto que lo vuelve significativo.
2. Elige una entrada concreta, preferiblemente acción, imagen o frase recordada; evita explicar la moraleja al inicio.
3. Construye pocas escenas con orientación, acción, reacción y transición clara.
4. Usa detalles sensoriales presentes en la ficha. No agregues clima, objetos, diálogo o pensamientos por conveniencia literaria.
5. Alterna escena y reflexión. Deja que el significado emerja antes de nombrarlo.
6. Termina con una imagen, decisión o eco del comienzo, no con una moraleja genérica.

Conserva la voz declarada en `materials/style/voice.md`. Si no existe, infiere una propuesta del texto del usuario y márcala para aprobación.

## Encabezado de trazabilidad

```markdown
---
source: ../entries/YYYY-MM-DD-slug.md
privacy: private | couple | publishable
status: narrative-draft | approved
---
```

## Preflight editorial

- Cada afirmación concreta se sostiene en la ficha.
- La prosa contiene escenas y detalles, no solo resumen sentimental.
- La voz es consistente y evita clichés, grandilocuencia y explicación redundante.
- Las reconstrucciones están formuladas como recuerdo aproximado, no como cita exacta.
- La historia conserva intimidad sin cruzar los límites de uso.

**Feedback y soporte:** comunica problemas metodológicos al mantenedor; corrige directamente incumplimientos de esta skill.
