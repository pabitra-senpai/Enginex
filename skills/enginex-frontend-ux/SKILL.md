---
name: enginex-frontend-ux
description: Frontend engineering and UI/UX for any platform - interface architecture, design systems and tokens, responsive and adaptive layouts, accessibility, interaction design, loading, empty and error states, forms, navigation, animation, rendering performance, and platform-specific design conventions. Use when building or changing any screen, component, layout, theme, or interaction on web, Android, iOS, or desktop, or when a UI feels inconsistent, cramped, janky, or inaccessible.
---

# Enginex Frontend and UX

Covers the UI side of phases 5, 7, and 9. Good UI is correct, consistent, accessible, fast, and native to its platform. Attractive but fragile UI is a defect.

## Workflow

1. **Define the task flow first.** Who is the user, what are they trying to do, what is the shortest path? Sketch the screens and transitions as a list before styling anything.
2. **Reuse the existing design system.** Find the project's tokens, components, and patterns. Extend them. Do not introduce a second style language.
3. **Design every state** (see state checklist).
4. **Build structure, then style.** Semantic structure and layout first, then tokens and polish.
5. **Check accessibility and responsiveness** with the checklists below.
6. **Verify on real conditions:** small and large screens, slow device, dark and light theme, large text, offline.

Reference: [design-system-and-a11y](references/design-system-and-a11y.md) for tokens, spacing, contrast numbers, and the accessibility checklist.

## State checklist for every screen and component

- **Loading:** a skeleton or progress indicator, not a blank screen. No layout jump when content arrives.
- **Content:** the normal case with realistic data, including long names, long text, many items, and missing images.
- **Empty:** explains why it is empty and offers the next action.
- **Error:** says what happened in plain words and offers retry or a way out. Keep prior content visible when a refresh fails.
- **Offline or degraded:** clear indication, cached content where possible.
- **Partial:** some data loaded, some failed.
- **Disabled or pending:** buttons show progress and cannot be double-submitted.
- **Success:** confirmation that is noticeable but not blocking.

## Interaction principles

- Respond to input immediately. Anything over about 100 ms needs visible feedback. Anything over about a second needs a progress indicator.
- Put the primary action where the thumb or cursor already is, and make it visually dominant. One primary action per view.
- Destructive actions need confirmation or undo. Undo is better than confirm dialogs.
- Forms: label every field, validate inline after the user leaves a field, keep user input on error, use the right input type and keyboard, support autofill, and never clear a form on failure.
- Navigation: predictable back behavior, preserved scroll and state on return, deep-linkable where the platform supports it.
- Do not hide essential actions behind gestures only.
- Respect system settings: dark mode, font scale, reduced motion, language, text direction.

## Layout and responsiveness

- Design mobile-first, then expand. Use flexible layouts (flex, grid, constraint or weight-based) instead of fixed pixel sizes.
- Test at the smallest supported width, the largest, and in landscape. Test with the largest system font size.
- Avoid horizontal scrolling of page-level content. Wide data (tables, code) scrolls inside its own container.
- Use the platform's breakpoints or window size classes for adaptive layouts (single pane to list-detail).
- Touch targets at least 44 to 48 logical pixels with adequate spacing.
- Safe areas and insets: keep content out of notches, system bars, and gesture areas.

## Visual consistency

- Colors, type scale, spacing, radius, elevation, and motion come from named tokens, not literals scattered in components.
- Keep a small, consistent spacing scale (for example multiples of 4 or 8).
- Limit font families and weights. Establish a clear hierarchy: one headline level per view, then body, then secondary.
- Dark and light themes both need real contrast checks. Do not invert colors blindly.
- Icons from one family at consistent sizes and stroke weights.

## Animation and rendering performance

- Animate only transform and opacity on the web, and equivalent cheap properties on native. Avoid animating layout-affecting properties.
- Motion explains change (where something came from, where it went). Keep it short (about 150 to 300 ms for most transitions) and honor reduced-motion settings.
- Lists: virtualize or lazily load long lists, give items stable keys and stable sizes, avoid heavy work in item rendering.
- Images: correct size for display, modern formats where supported, lazy loading, placeholders to prevent layout shift.
- Avoid re-rendering large trees for small changes: keep state local, memoize deliberately where profiling shows a need.
- Profile before optimizing. See `enginex-performance`.

## Platform conventions

Follow the platform's native patterns instead of imposing one look everywhere. Details live in the platform skills: `enginex-platform-android`, `enginex-platform-ios`, `enginex-platform-web`, `enginex-platform-desktop`. A cross-platform codebase should still honor each platform's navigation, gestures, typography defaults, and system integration.

## Common mistakes

- Designing only the happy path with perfect data.
- Hardcoded colors and sizes that break in dark mode or large text.
- Using color alone to convey meaning.
- Placeholders as labels.
- Custom controls that lose keyboard, focus, and screen reader behavior.
- Layout that works only on the developer's device.
- Animation that blocks input or ignores reduced-motion.
- Re-implementing a component that already exists in the project.

## Exit gate

All states designed, accessibility checklist passed, tested at extreme sizes and in both themes, no new style language introduced.
