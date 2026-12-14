# Shared UI components

## Stack and component model

- Backend/rendering: Flask routes with Jinja templates.
- UI framework: none; templates render server-side HTML.
- Styling: Bootstrap 5.3.3 CDN plus `static/css/style.css`.
- Charts: Chart.js 4.4.4 CDN on Dashboard and Laporan.
- Icons: Material Symbols Outlined CDN.
- Shared component source directory: none. Reusable UI is expressed through Jinja `base.html` and CSS classes.

## `.ss-card`

- Source: `static/css/style.css`
- Description: shared panel with header/body slots, used throughout the signed-in app.
- Source code:

```css
.ss-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-card);
}

.ss-card .card-header-custom {
    padding: 18px 22px;
    border-bottom: 1px solid var(--border-light);
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.ss-card .card-header-custom .card-title {
    font-size: 15px;
    font-weight: 700;
    color: var(--text-primary);
}

.ss-card .card-body-custom {
    padding: 22px;
}
```

## `.kpi-card`

- Source: `static/css/style.css`
- Description: inventory metric surface; modifier classes indicate semantic status.
- Source code:

```css
.kpi-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-card);
    position: relative;
    overflow: hidden;
    height: 100%;
}

.kpi-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 4px;
    height: 100%;
    border-radius: 4px 0 0 4px;
}

.kpi-card.kpi-primary::before { background: var(--primary); }
.kpi-card.kpi-success::before { background: var(--success); }
.kpi-card.kpi-warning::before { background: var(--warning); }
.kpi-card.kpi-info::before { background: var(--info); }
.kpi-card.kpi-danger::before { background: var(--danger); }
```

## Button classes

- Source: `static/css/style.css`
- Description: primary and outline actions, plus compact icon actions.
- Source code:

```css
.btn-primary-ss {
    background: linear-gradient(135deg, var(--primary), var(--primary-dark));
    color: white;
    border: none;
    padding: 10px 22px;
    border-radius: var(--radius-sm);
    font-size: 13.5px;
    font-weight: 600;
    font-family: 'Inter', sans-serif;
    cursor: pointer;
    transition: color 150ms ease, background-color 150ms ease, box-shadow 150ms ease, transform 160ms var(--ease-out);
    display: inline-flex;
    align-items: center;
    gap: 8px;
    box-shadow: 0 2px 6px rgba(183, 0, 17, 0.25);
}

.btn-outline-ss {
    background: transparent;
    color: var(--text-secondary);
    border: 1px solid var(--border-color);
    padding: 10px 22px;
    border-radius: var(--radius-sm);
    font-size: 13.5px;
    font-weight: 600;
    font-family: 'Inter', sans-serif;
    cursor: pointer;
    transition: color 150ms ease, background-color 150ms ease, border-color 150ms ease, transform 160ms var(--ease-out);
    display: inline-flex;
    align-items: center;
    gap: 8px;
}

.action-btn {
    width: 34px;
    height: 34px;
    border-radius: var(--radius-sm);
    border: 1px solid var(--border-color);
    background: transparent;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    color: var(--text-secondary);
    transition: color 150ms ease, background-color 150ms ease, border-color 150ms ease, transform 160ms var(--ease-out);
    font-size: 18px;
}
```

## Form fields

- Source: `static/css/style.css`
- Description: shared input/select/textarea styling and focus state.
- Source code:

```css
.ss-input,
.ss-select,
.ss-textarea {
    width: 100%;
    padding: 10px 14px;
    border: 1px solid var(--border-color);
    border-radius: var(--radius-sm);
    font-size: 13.5px;
    font-family: 'Inter', sans-serif;
    color: var(--text-primary);
    background: var(--bg-card);
    transition: border-color 150ms ease, box-shadow 150ms ease, background-color 150ms ease;
}

.ss-input:focus,
.ss-select:focus,
.ss-textarea:focus {
    outline: none;
    border-color: var(--primary);
    box-shadow: 0 0 0 3px var(--primary-10);
}
```
