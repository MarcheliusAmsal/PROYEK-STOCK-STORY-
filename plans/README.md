# Animation improvement plans

Audit baseline: commit `852d423`. Implementation statuses below reflect the current workspace.

| Plan | Title | Severity | Status |
| --- | --- | --- | --- |
| [001](./001-stop-chart-entrance-animation.md) | Stop chart entrance animation | HIGH | IMPLEMENTED; browser check pending |
| [002](./002-standardize-entry-easing.md) | Standardize entry easing tokens | LOW | IMPLEMENTED; feel-check pending |
| [003](./003-restore-mobile-drawer-motion.md) | Restore mobile drawer motion | MEDIUM | IMPLEMENTED; feel-check pending |
| [004](./004-support-reduced-motion.md) | Support reduced-motion preferences | MEDIUM | IMPLEMENTED; feel-check pending |

## Recommended execution order

1. **001** disables recurring animation on functional chart data; confirm the charts render and hover interactions remain intact.
2. **002** and **003** are implemented; check the modal/toast entrances and drawer on a phone viewport.
3. **004** is implemented; verify the reduced-motion experience in browser DevTools.

Do not combine these plans with broader redesigns. Plans 001 and 003 have the highest user-visible leverage; 002 is a small prerequisite for consistent easing, and 004 covers accessibility.

## Audit findings

| Category | Result |
| --- | --- |
| Purpose & frequency | Dashboard and report charts now render without entrance animation. Short color/focus changes and FAQ disclosure feedback remain for interaction/state clarity. |
| Easing & duration | Toast and modal entrances use the shared `--ease-out` curve; their durations remain within the documented budgets. |
| Physicality & origin | Mobile drawer has an interruptible transform transition. Modal remains centered; toast enters from the right edge. |
| Interruptibility | **Finding:** entry keyframes restart if re-triggered during entrance, but these are occasional toast/modal surfaces. No evidence of gesture-driven or high-frequency keyframe animation. No standalone plan recommended. |
| Performance | **Finding:** Chart.js default animation runs for 1000ms on functional data; plan 001 removes that repeated work. FAQ max-height/padding is the documented accordion exception. No `transition: all`, blur animation, or JavaScript frame loop found. |
| Accessibility | Reduced-motion preference now suppresses drawer/button movement, fades toast/modal entries, and stops FAQ icon rotation while preserving disclosure and color feedback. |
| Cohesion & tokens | Shared `--ease-out` and `--ease-drawer` tokens drive the selected entry/drawer motion. No parallel timing scale was added. |
| Missed opportunities | The identified drawer and button feedback opportunities are implemented. No additional delight animation is recommended for this task-focused inventory dashboard. |

Chart.js documents a default 1000ms animation; the three app chart instances opt out with `options.animation: false`: [Chart.js animation configuration](https://www.chartjs.org/docs/latest/configuration/animations.html).
