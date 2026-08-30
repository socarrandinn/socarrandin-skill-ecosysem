---
name: socarrandin-ui
description: 'Use when adding or editing screens, buttons, inputs, forms, search fields, lists, or any UI element in this monorepo''s apps (apps/percentil, apps/trici-go-driver, or any app that depends on @socarrandin/ui). Mandates importing UI from @socarrandin/ui instead of reimplementing controls with raw Pressable/TextInput/Text or hardcoding colors. Triggers: writing Button, Input, RadioGroup, SearchField, Grid, Card, Switch, Text, status badges, form fields, or any styled Pressable.'
---

# socarrandin-ui

## Core Rule

**Every control, input, button, form field, and themed surface in app code MUST come from `@socarrandin/ui`.** Never reimplement what the package provides. Custom local components (e.g. `Card`, `Section`, `Segmented`, `StatusBadge`) must be composed FROM ui primitives (`Grid`, `RadioGroup`, `Text`, `useAppColors`), not from scratch `StyleSheet` + hex colors.

Violating the letter of this rule is violating the spirit of this rule.

## When to Use

- Any `Pressable` in app code → it's almost always a `Button` (or `RadioGroup.Item`)
- Any `TextInput` → it's an `Input` (or `FormTextField` inside RHF forms)
- Any text styled with hex color → use `useAppColors()` tokens (or `brand.*` in percentil's palette for brand-only colors)
- Any search box → `SearchField` (compound: `.Group`, `.SearchIcon`, `.Input`, `.ClearButton`)
- Any grid layout → `Grid` + `Grid.Item` (children MUST be `Grid.Item`, not raw views)
- Any exclusive option picker → `RadioGroup` + `RadioGroup.Item` + `Radio` (or `FormRadioGroupField` in RHF forms)
- Any button with icon+label → `Button` with `<Button.Label>` child
- Any card/container with sections → `Card` (compound: `.Header`, `.Body`, `.Title`, `.Description`, `.Footer`)
- Any pressable with visual feedback → `PressableFeedback` (compound: `.Scale`, `.Highlight`, `.Ripple`)
- Any form screen → react-hook-form + zod + `Form*` fields (`FormTextField`, `FormBirthDayField`, `FormRadioGroupField`, ...)

## Catalog (what exists in packages/ui)

| Need | Use | Notes |
|------|-----|-------|
| Button | `Button` (compound `Button.Label`) | variants: primary, secondary, tertiary, outline, ghost, danger, danger-soft; sizes sm/md/lg; `isIconOnly` |
| Card | `Card` (compound `.Header`, `.Body`, `.Title`, `.Description`, `.Footer`) | variants: default, secondary, tertiary, transparent; extends Surface |
| Pressable with feedback | `PressableFeedback` (compound `.Scale`, `.Highlight`, `.Ripple`) | `isDisabled`, `animation` config; wraps children with scale-on-press |
| Text input (uncontrolled) | `Input` | via `SearchField.Input` or standalone |
| Text input (RHF) | `FormTextField` | `control`, `name`, `label`, `endContent` |
| Date (RHF) | `FormBirthDayField` | `output="iso"` |
| Radio group (RHF) | `FormRadioGroupField` | options: {value, label, description?, icon?} |
| Radio group (controlled) | `RadioGroup` + `RadioGroup.Item` + `Radio` | compound: `<RadioGroup value onValueChange><RadioGroup.Item value>...<Radio/></RadioGroup.Item></RadioGroup>` |
| Search | `SearchField` (compound) | `.Group`, `.SearchIcon`, `.Input`, `.ClearButton`; controlled: `value` + `onChange` |
| Switch | `Switch` | `isSelected` + `onSelectedChange` |
| Grid | `Grid` + `Grid.Item` | `columns`, `gap`; children must be `Grid.Item` |
| Colors | `useAppColors()` | token object (accent, danger, muted, surface, border, ...); percentil brand colors via `@/theme/palette` `brand` |
| Text | `Text` | styled via style prop |
| Toast | `useToast()` | `toast.show(msg)` |

## Correct Patterns

```tsx
// Button with icon + label
<Button size="lg" onPress={submit} isDisabled={busy}>
  <Calculator size={22} color="#FFFFFF" />
  <Button.Label>{t("home:newMeasurement")}</Button.Label>
</Button>

// Card with sections
<Card variant="secondary">
  <Card.Body>
    <Card.Title>Nombre del paciente</Card.Title>
    <Card.Description>Descripción breve del contenido</Card.Description>
  </Card.Body>
  <Card.Footer>
    <Button variant="primary"><Button.Label>Ver detalle</Button.Label></Button>
  </Card.Footer>
</Card>

// PressableFeedback with highlight + scale on a card
<PressableFeedback onPress={openDetail}>
  <PressableFeedback.Highlight />
  <Card variant="default">
    <Card.Body>
      <Card.Title>Tarjeta presionable</Card.Title>
    </Card.Body>
  </Card>
</PressableFeedback>

// PressableFeedback with ripple (Android-style)
<PressableFeedback onPress={handlePress}>
  <PressableFeedback.Ripple animation={{ backgroundColor: colors.accent }} />
  <View style={styles.content}>...</View>
</PressableFeedback>

// Controlled radio cards (grid of 2)
<RadioGroup value={value ?? undefined} onValueChange={(v) => onChange(v as T)}>
  <Grid columns={2} gap={4}>
    {options.map((opt) => (
      <Grid.Item key={opt.value}>
        <RadioGroup.Item value={opt.value} style={styles.option}>
          <View style={styles.content}>{opt.icon}<Text>{opt.label}</Text></View>
          <Radio />
        </RadioGroup.Item>
      </Grid.Item>
    ))}
  </Grid>
</RadioGroup>

// Search field
<SearchField value={query} onChange={setQuery}>
  <SearchField.Group>
    <SearchField.SearchIcon />
    <SearchField.Input placeholder={t("patients:search")} />
    <SearchField.ClearButton />
  </SearchField.Group>
</SearchField>
```

## Anti-Patterns (found in the wild — forbidden)

| Anti-pattern | Fix |
|---|---|
| `Pressable` + custom styles as a button | `Button` (pick variant) |
| `TextInput` + manual search icon wrapper | `SearchField` |
| `Grid` children that are not `Grid.Item` | wrap each cell in `Grid.Item` |
| Custom Pressable radio cards with `accessibilityRole="radio"` | `RadioGroup` + `RadioGroup.Item` + `Radio` |
| Hardcoded hex `#5B6478`-style text colors | `useAppColors()` tokens (`colors.muted`) |
| Custom submit gate (`canSubmit` boolean) | `handleSubmit(schema-validated-callback)` via RHF |
| Duplicating ui controls in `src/components/` | delete local file; import from `@socarrandin/ui` |
| View + StyleSheet as card container | `Card` (wraps Surface, has compound sections) |
| Pressable + manual scale/opacity feedback | `PressableFeedback` (built-in Reanimated scale + overlays) |
| `View` with `onPress` + highlight overlay hack | `PressableFeedback` + `.Highlight` or `.Ripple` |

## Common Mistakes

- Forgetting `Grid.Item`: cells collapse to full width. Every direct child of `Grid` must be `Grid.Item`.
- `RadioGroup.Item` children: put content + trailing `<Radio />` inside; never style `RadioGroup` root with column layout expecting to override item rows — use `Grid` for card grids.
- `SearchField.Input` placeholder: pass `placeholder` explicitly (the package default is its own `ui:forms.searchPlaceholder` resource key, absent in percentil).
- Styles in module-level `StyleSheet.create` cannot call `useAppColors()` — build style arrays inside the component (pattern: `[styles.base, { color: colors.muted }]`).
- `Button` with `variant="outline"` + tall custom height: keep `height` in style prop, not in `StyleSheet` border logic (variant sets border).
- `Card` without sections: always wrap content in `Card.Body`, title in `Card.Title`, etc. — don't put raw `Text` directly inside `Card`.
- `PressableFeedback` with `style` function: the `style` prop is forwarded to inner `Pressable` (supports function form), but animated styles go through `animation` config, not `style`.
- `PressableFeedback.Highlight`/`.Ripple` without `PressableFeedback` root: these compound parts depend on context — must be nested inside `PressableFeedback`.

## Verification

- `npm run typecheck` and `npm run lint` clean (from repo root)
- `git grep -l "Pressable" apps/*/src` should only match `packages/ui` internals or list-row pressables that legitimately wrap non-button cards — button-like usage must be `Button`
- No `TextInput` imports outside packages/ui in app code
