# 002 — Standardize entry easing tokens

- **Status**: IMPLEMENTED — manual feel-check pending
- **Commit**: 852d423
- **Severity**: LOW
- **Category**: Easing & duration; cohesion & tokens
- **Estimated scope**: 1 CSS file, small change

## Problem

The crisp inventory dashboard has no shared easing tokens. Its toast and modal entrances use the generic CSS `ease`, although entering UI should start promptly and settle smoothly. Their durations (300ms toast; 200ms overlay; 250ms modal) fit the documented toast/modal budgets and should remain unchanged.

Current token area (`static/css/style.css:36-49`):

```css
    --sidebar-width: 250px;
    --topbar-height: 64px;

    --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);
```

Current entrance declarations (`static/css/style.css:1021`, `1090`, and `1103`):

```css
    animation: flashSlideIn 0.3s ease;
    animation: fadeIn 0.2s ease;
    animation: scaleIn 0.25s ease;
```

## Target

Add the shared UI entry curve from the animation audit playbook and use it for these three entrances without changing durations or keyframes:

```css
    --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
```

```css
    animation: flashSlideIn 0.3s var(--ease-out);
    animation: fadeIn 0.2s var(--ease-out);
    animation: scaleIn 0.25s var(--ease-out);
```

Also add the drawer curve token, for the mobile drawer plan:

```css
    --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
```

Place both tokens in `:root` beside the existing color, dimension, and shadow tokens. Do not introduce an additional duration-token system.

## Repo conventions to follow

- Design tokens live in the `:root` rule at the top of `static/css/style.css`.
- This is currently the only stylesheet; there are no existing motion tokens or curve conventions to preserve.
- Values are from the animation audit playbook: `--ease-out` for entering UI and `--ease-drawer` for drawer movement.

## Steps

1. Add the two easing custom properties to `:root` in `static/css/style.css`.
2. Replace `ease` with `var(--ease-out)` in the toast, modal overlay, and modal box animation declarations. Preserve their current durations and animation names.
3. Leave all other transitions, keyframes, and timing untouched.

## Boundaries

- Do NOT alter source markup, animation keyframes, durations, or any non-entry transition.
- Do NOT add dependencies or a general-purpose motion framework.
- If any current animation declaration differs from the excerpt, stop and report the drift.

## Verification

- **Mechanical**: Confirm both easing tokens occur once in `:root`, all three entry declarations reference `var(--ease-out)`, and no duration changed.
- **Feel check**: Trigger a flash message and each modal. Confirm entrances start promptly and settle without a slow-start feel. Replay the modal entrance at 10% speed in DevTools to confirm no keyframe or opacity change was introduced.
- **Done when**: The three existing entrances use the shared ease-out curve and retain their current movement and duration.
