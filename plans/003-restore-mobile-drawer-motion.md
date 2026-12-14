# 003 — Restore mobile drawer motion

- **Status**: IMPLEMENTED — manual mobile feel-check pending
- **Commit**: 852d423
- **Severity**: MEDIUM
- **Category**: Physicality & origin; interruptibility; missed opportunity
- **Estimated scope**: 1 CSS file, small change

## Problem

At mobile widths, the sidebar changes from offscreen to onscreen when `#sidebarToggle` toggles the `open` class. The base `.sidebar` rule currently has no transition, so the panel teleports instead of showing the spatial relationship to its left-edge origin. This toggle is a recurring navigation action. Its transition should be brief and retarget smoothly if toggled again mid-motion.

Current sidebar base (`static/css/style.css:116-130`):

```css
.sidebar {
    width: var(--sidebar-width);
    height: 100vh;
    position: fixed;
    top: 0;
    left: 0;
    z-index: 1000;
    background: var(--bg-sidebar);
    border-right: 1px solid var(--border-color);
    display: flex;
    flex-direction: column;
    overflow-y: auto;
}
```

Current mobile states (`static/css/style.css:1182-1189`):

```css
@media (max-width: 768px) {
    .sidebar {
        transform: translateX(-100%);
    }

    .sidebar.open {
        transform: translateX(0);
    }
```

The class is toggled by the menu button in `templates/base.html:167-170`.

## Target

Add one transform-only transition to the base `.sidebar` rule:

```css
    transition: transform 250ms var(--ease-drawer);
```

`--ease-drawer` is defined by plan 002 as `cubic-bezier(0.32, 0.72, 0, 1)`. Keep both mobile transforms unchanged. Do not animate the desktop sidebar, its width, or layout properties.

## Repo conventions to follow

- Sidebar layout and responsive visibility rules are in `static/css/style.css`.
- The toggle adds/removes `.open` in `templates/base.html`; no new JavaScript is required.
- Implement plan 002 first so `--ease-drawer` exists before this transition references it.

## Steps

1. Add `transition: transform 250ms var(--ease-drawer);` to the base `.sidebar` declaration in `static/css/style.css`.
2. Keep the rule on `.sidebar` so opening and closing retarget from the current transform when the user toggles quickly.
3. Leave the desktop state, mobile offsets, and menu-toggle script unchanged.

## Boundaries

- Do NOT change `templates/base.html` or toggle behavior.
- Do NOT animate width, margin, left, top, or padding.
- Do NOT add an overlay, backdrop, new dismissal behavior, or dependencies.
- If the sidebar rules differ from the excerpts, stop and report the drift.

## Verification

- **Mechanical**: Confirm only the base sidebar receives the transform transition and both mobile transform values remain as shown.
- **Feel check**: At a phone viewport, open and close the drawer repeatedly, including reversing direction mid-slide. Confirm movement tracks from the left edge, content does not reflow, and no restart/jump occurs. At desktop width, confirm the sidebar remains stationary.
- **Done when**: Mobile drawer entry and exit are interruptible 250ms transform transitions; desktop behavior is unchanged.
