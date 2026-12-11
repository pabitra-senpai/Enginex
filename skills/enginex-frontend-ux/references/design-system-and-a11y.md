# Design System and Accessibility Reference

## Contents

1. Design tokens
2. Spacing and type scale
3. Contrast requirements
4. Accessibility checklist
5. Form checklist
6. Responsive checklist

## 1. Design tokens

Tokens are named design decisions. Components consume tokens, never raw values.

| Token group | Examples |
|---|---|
| Color roles | `surface`, `on-surface`, `primary`, `on-primary`, `error`, `outline`, `surface-variant` |
| Typography | `display`, `headline`, `title`, `body`, `label`, each with size, weight, line height |
| Spacing | `space-1` through `space-8` on a fixed scale |
| Shape | `radius-sm`, `radius-md`, `radius-lg`, `radius-full` |
| Elevation | `elevation-0` through `elevation-4` |
| Motion | `duration-short`, `duration-medium`, easing curves |

Name by role, not by value (`primary`, not `blue-500`), so themes can change values without touching components. Keep one definition per theme (light, dark, high contrast where supported).

## 2. Spacing and type scale

- Spacing scale based on a 4 or 8 unit grid, for example 4, 8, 12, 16, 24, 32, 48.
- Type scale with a consistent ratio. Body text is generally 14 to 18 logical pixels depending on platform. Line height around 1.4 to 1.6 for body text.
- Line length for reading text: roughly 45 to 80 characters.
- Do not put critical text below the platform's minimum readable size.

## 3. Contrast requirements

Based on WCAG 2.x level AA:

- Normal text against its background: contrast ratio at least 4.5 to 1.
- Large text (about 18 pt regular or 14 pt bold and up): at least 3 to 1.
- User interface components and meaningful graphics (borders of inputs, icons that carry meaning, focus indicators): at least 3 to 1.
- Check every theme and every state (disabled is exempt but should remain discernible, hover, focus, error).

## 4. Accessibility checklist

- [ ] Every interactive element is reachable and operable by keyboard (or switch and screen-reader gestures on mobile) in a logical order.
- [ ] Visible focus indicator on every focusable element.
- [ ] Every control has an accessible name. Icon-only buttons have a text label for assistive tech.
- [ ] Images have meaningful alternative text, or are marked decorative.
- [ ] Headings and landmarks reflect structure. One main heading per page or screen.
- [ ] State changes are announced (loading finished, error appeared, item added) through live regions or the platform equivalent.
- [ ] Information is never conveyed by color alone.
- [ ] Text scales with system font size without clipping or overlap.
- [ ] Touch targets are large enough and not crowded.
- [ ] Motion respects the reduced-motion preference. No flashing content.
- [ ] Time limits can be extended or are absent.
- [ ] Custom components expose correct role, state, and value to assistive tech.
- [ ] Tested with a screen reader on at least one real path: TalkBack on Android, VoiceOver on iOS and macOS, NVDA or VoiceOver for web.

## 5. Form checklist

- [ ] Visible label for each field, programmatically associated.
- [ ] Correct input type, keyboard, and autocomplete hint.
- [ ] Required and optional fields are indicated.
- [ ] Validation message appears next to the field, describes how to fix it, and is exposed to assistive tech.
- [ ] Submit is disabled or shows progress while pending. Duplicate submit is prevented and also handled server-side.
- [ ] User input is preserved on error.
- [ ] Sensitive fields use the platform's secure input and are not logged.

## 6. Responsive checklist

- [ ] Works at the smallest supported width and in landscape.
- [ ] Works at the maximum system font and display scale.
- [ ] Long strings, long lists, and missing data do not break layout.
- [ ] Right-to-left layout works if the app may be localized for RTL languages.
- [ ] Safe areas and system bars respected.
- [ ] Large screens (tablet, desktop, foldable) use space well rather than stretching a phone layout.
- [ ] Both light and dark themes verified.
