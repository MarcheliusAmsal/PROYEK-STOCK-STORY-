# 004 — Support reduced-motion preferences

- **Status**: IMPLEMENTED — manual reduced-motion check pending
- **Commit**: 852d423
- **Severity**: MEDIUM
- **Category**: Accessibility
- **Estimated scope**: 1 CSS file, small change

## Problem

The stylesheet now has an initial `prefers-reduced-motion` rule that suppresses the mobile drawer slide and button press scale. Toast, modal, and FAQ motion still need reduced-motion treatment. The remaining CSS includes a toast slide, modal scale, and FAQ disclosure rotation/expansion.

Current FAQ motion declarations (`static/css/style.css:956-977`):

```css
.faq-question .material-symbols-outlined {
    font-size: 20px;
    color: var(--text-muted);
    transition: transform 150ms ease;
}

.faq-answer {
    padding: 0 20px;
    max-height: 0;
    overflow: hidden;
    transition: max-height 150ms ease, padding 150ms ease;
}
```

The remaining entrance declarations are exactly:

```css
    animation: flashSlideIn 0.3s ease;
    animation: fadeIn 0.2s ease;
    animation: scaleIn 0.25s ease;
```

## Target

After plan 002 completes the entry easing changes, extend the existing `@media (prefers-reduced-motion: reduce)` block in `static/css/style.css`. Keep immediate visual feedback and opacity-only entrances, but drop positional/scaling/rotational movement:

```css
@media (prefers-reduced-motion: reduce) {
    .sidebar {
        transition: none;
    }

    .action-btn:active,
    .btn-primary-ss:active,
    .btn-outline-ss:active {
        transform: none;
    }

    .flash-msg {
        animation: fadeIn 0.2s var(--ease-out);
    }

    .modal-box {
        animation: fadeIn 0.2s var(--ease-out);
    }

    .faq-question .material-symbols-outlined {
        transition: none;
    }
}
```

Keep `.modal-overlay`'s existing opacity-only `fadeIn`, the FAQ answer's short max-height/padding transition (it communicates disclosure), and all 150ms color/focus feedback unchanged. The toast and modal-box should fade without translation or scale in reduced-motion mode.

## Repo conventions to follow

- Global component motion and responsive overrides live in `static/css/style.css`.
- Existing opacity-only `@keyframes fadeIn` is defined in that file and can be reused.
- Use the `--ease-out` token from plan 002; do not add a second easing token.

## Steps

1. Confirm plan 002 has added `--ease-out` to `:root`; the drawer transition and reduced-motion overrides for sidebar/button transforms are already implemented.
2. Extend the existing reduced-motion media query with the toast, modal-box, and FAQ icon declarations above.
3. Do not disable the FAQ answer expansion or ordinary color/focus transitions.

## Boundaries

- Do NOT modify markup, JavaScript, animation keyframes, or non-motion styles.
- Do NOT globally set `animation: none` or `transition: none`; preserve opacity and comprehension feedback as specified.
- Do NOT add a dependency.
- If the source motion declarations no longer match the excerpts, stop and report the drift.

## Verification

- **Mechanical**: Confirm the existing media query overrides the sidebar, button active transforms, toast, modal box, and FAQ icon as specified; verify there is no duplicate `prefers-reduced-motion` rule.
- **Feel check**: In browser DevTools Rendering, switch between `no-preference` and `prefers-reduced-motion: reduce`. Under reduced motion, confirm the sidebar changes state without sliding, toast/modal entries fade without sliding or scaling, FAQ answers still reveal, and hover/focus feedback remains visible.
- **Done when**: Reduced-motion preference removes spatial/rotational movement without hiding alerts or removing disclosure and focus feedback.
