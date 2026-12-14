# 001 — Stop chart entrance animation

- **Status**: IMPLEMENTED — visual interaction check pending
- **Commit**: 852d423
- **Severity**: HIGH
- **Category**: Purpose & frequency; performance
- **Estimated scope**: 2 template files, small change

## Problem

Chart.js 4.4.4 animates charts by default for 1000ms. These charts present inventory and transaction data, and are recreated whenever users load the dashboard or report page. Animating functional data on each mount delays reading it without representing a new user-triggered value change.

Current dashboard line chart options (`templates/dashboard.html:197`):

```js
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
```

The dashboard doughnut chart (`templates/dashboard.html:227`) and report doughnut chart (`templates/laporan.html:219`) use the same options shape and also omit `animation`.

Chart.js documents that charts animate by default and that `options.animation = false` disables all chart animations: [Chart.js animation configuration](https://www.chartjs.org/docs/latest/configuration/animations.html#disabling-animation).

## Target

Set `animation: false` in each of the three chart instance `options` objects. Example:

```js
        options: {
            animation: false,
            responsive: true,
            maintainAspectRatio: false,
```

Apply the same option to both chart instances in `templates/dashboard.html` and the chart instance in `templates/laporan.html`. Do not disable hover tooltips or change chart data, colors, layout, or responsiveness.

## Repo conventions to follow

- Chart instances and their options are defined inline in each template's `{% block scripts %}`.
- Keep the option in the instance-level `options` object; do not change global Chart.js defaults.

## Steps

1. In `templates/dashboard.html`, add `animation: false` to the options for `chartMasukKeluar` and `chartKategori`.
2. In `templates/laporan.html`, add `animation: false` to the options for `laporanChart`.
3. Confirm all three Chart.js instances have that option and the charts still render their complete data immediately.

## Boundaries

- Do NOT change chart types, datasets, formatting, interaction, or layout.
- Do NOT upgrade Chart.js or add a dependency.
- If the chart initialization differs from the excerpts above, stop and report the drift rather than improvising.

## Verification

- **Mechanical**: Search the three chart instance option blocks and confirm `animation: false` is present in each. No build or test suite is needed for this configuration-only edit.
- **Feel check**: Load Dashboard and Laporan. Confirm line and doughnut charts are readable immediately with no draw-in animation; hover each chart and confirm existing tooltips/legend interactions still work.
- **Done when**: All three charts render without mount animation and retain their existing interactions.
