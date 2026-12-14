# Extractable components

No React/Vue component source exists. For design consistency, treat these Jinja/CSS patterns as reusable visual components. Preserve the actual Flask/Jinja structure when implementing approved designs.

## AppShell
- Source: `templates/base.html`
- Category: layout
- Description: fixed sidebar and top bar around the active route's main content, with flash messages.
- Props/state: active route is represented by the `page_title`-derived `nav-item.active`; account label/avatar uses session values.
- Hardcoded: StockStory logo, Indonesian menu labels, Material Symbols names, CSS classes.

## MetricCard
- Source: `templates/dashboard.html`, styled in `static/css/style.css`
- Category: basic
- Description: KPI label, value, explanatory line, and semantic icon/status modifier.
- Props/state: label, formatted value, supporting detail, semantic tone.
- Hardcoded: metric definitions and icons.

## PanelCard
- Source: `templates/dashboard.html` and other pages, styled in `static/css/style.css`
- Category: basic
- Description: `.ss-card` with optional `.card-header-custom` and `.card-body-custom`.
- Props/state: title and content.
- Hardcoded: component class names, border, radius, spacing, shadow token.

## ActionButton
- Source: templates and `static/css/style.css`
- Category: basic
- Description: `.btn-primary-ss`, `.btn-outline-ss`, and `.action-btn` variants.
- Props/state: label, destination/submit behavior, optional icon, semantic intent.
- Hardcoded: styles and Material Symbols icon vocabulary.
