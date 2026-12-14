# Theme and style source

## Compact token summary

- Brand primary: `#b70011`; dark `#8c000d`; light `#e6001a`.
- Status colors: success `#16a34a`, warning `#f59e0b`, danger `#dc2626`, info `#2563eb`.
- Surfaces: page `#f8fafc`, card/sidebar `#ffffff`; text `#1e293b`, secondary `#64748b`, muted `#94a3b8`.
- Font: Inter, then system sans-serif.
- Radii: 6px, 10px, 14px, 20px.
- Shared easing: `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`; `--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1)`.
- Layout breakpoints: 768px and 576px; sidebar 250px; topbar 64px.
- Shadows are small, with card elevation kept subtle.

## Full stylesheet source — `static/css/style.css`

```css
/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   StockStory â€” Global Styles
   Theme: Modern Minimalis (Merah-Putih)
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */

/* â”€â”€ CSS Variables â”€â”€ */
:root {
    --primary: #b70011;
    --primary-dark: #8c000d;
    --primary-light: #e6001a;
    --primary-subtle: #fef2f2;
    --primary-10: rgba(183, 0, 17, 0.10);
    --primary-20: rgba(183, 0, 17, 0.20);

    --bg-page: #f8fafc;
    --bg-card: #ffffff;
    --bg-sidebar: #ffffff;

    --text-primary: #1e293b;
    --text-secondary: #64748b;
    --text-muted: #94a3b8;
    --text-white: #ffffff;

    --border-color: #e2e8f0;
    --border-light: #f1f5f9;

    --success: #16a34a;
    --success-bg: #f0fdf4;
    --warning: #f59e0b;
    --warning-bg: #fffbeb;
    --danger: #dc2626;
    --danger-bg: #fef2f2;
    --info: #2563eb;
    --info-bg: #eff6ff;

    --sidebar-width: 250px;
    --topbar-height: 64px;

    --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
    --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);

    --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);
    --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.07), 0 2px 4px -2px rgba(0, 0, 0, 0.05);
    --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.08), 0 4px 6px -4px rgba(0, 0, 0, 0.04);
    --shadow-card: 0 1px 3px rgba(0, 0, 0, 0.06), 0 1px 2px rgba(0, 0, 0, 0.04);

    --radius-sm: 6px;
    --radius-md: 10px;
    --radius-lg: 14px;
    --radius-xl: 20px;

}

/* â”€â”€ Reset & Base â”€â”€ */
*,
*::before,
*::after {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

html {
    overflow-x: hidden;
}

body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    background: var(--bg-page);
    color: var(--text-primary);
    line-height: 1.6;
    overflow-x: hidden;
    width: 100%;
    min-height: 100vh;
    -webkit-font-smoothing: antialiased;
}

a {
    text-decoration: none;
    color: inherit;
}

/* â”€â”€ Layout â”€â”€ */
.app-wrapper {
    display: flex;
    min-height: 100vh;
    width: 100%;
    max-width: 100vw;
    overflow-x: hidden;
    position: relative;
}

.main-area {
    flex: 1;
    margin-left: var(--sidebar-width);
    display: flex;
    flex-direction: column;
    min-height: 100vh;
    min-width: 0;
    width: calc(100% - var(--sidebar-width));
    max-width: calc(100% - var(--sidebar-width));
    overflow-x: hidden;
}

.content-wrapper {
    flex: 1;
    padding: 28px 32px;
    margin-top: var(--topbar-height);
    width: 100%;
    max-width: 100%;
    min-width: 0;
    overflow-x: hidden;
    box-sizing: border-box;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   SIDEBAR
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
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
    transition: transform 250ms var(--ease-drawer);
    overflow-y: auto;
}

/* â”€â”€ Brand â”€â”€ */
.sidebar-brand {
    padding: 20px 22px;
    display: flex;
    align-items: center;
    gap: 12px;
    border-bottom: 1px solid var(--border-light);
}

.sidebar-brand .brand-icon {
    width: 42px;
    height: 42px;
    border-radius: var(--radius-md);
    background: #e80018;
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 22px;
    flex-shrink: 0;
    overflow: hidden;
    box-shadow: 0 2px 8px rgba(183, 0, 17, 0.3);
}

.brand-logo-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}

.sidebar-brand .brand-text {
    display: flex;
    flex-direction: column;
}

.sidebar-brand .brand-text .brand-name {
    font-weight: 700;
    font-size: 16px;
    color: var(--text-primary);
    letter-spacing: -0.3px;
}

.sidebar-brand .brand-text .brand-sub {
    font-size: 11px;
    color: var(--text-muted);
    font-weight: 500;
}

/* â”€â”€ Nav â”€â”€ */
.sidebar-nav {
    flex: 1;
    padding: 16px 12px;
}

.nav-section-label {
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-muted);
    padding: 8px 14px 6px;
    margin-top: 8px;
}

.nav-item {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 10px 14px;
    border-radius: var(--radius-sm);
    color: var(--text-secondary);
    font-size: 13.5px;
    font-weight: 500;
    cursor: pointer;
    margin-bottom: 2px;
    position: relative;
}

.nav-item:hover {
    background: var(--primary-10);
    color: var(--primary);
}

.nav-item.active {
    background: var(--primary);
    color: var(--text-white);
    font-weight: 600;
    box-shadow: 0 2px 8px rgba(183, 0, 17, 0.25);
}

.nav-item.active .material-symbols-outlined {
    color: var(--text-white);
}

.nav-item .material-symbols-outlined {
    font-size: 20px;
    width: 20px;
    text-align: center;
}

.nav-item .nav-badge {
    margin-left: auto;
    background: var(--danger);
    color: white;
    font-size: 10px;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 10px;
    min-width: 18px;
    text-align: center;
}

.nav-item.active .nav-badge {
    background: rgba(255, 255, 255, 0.3);
}

/* â”€â”€ Sidebar Footer â”€â”€ */
.sidebar-footer {
    padding: 14px 12px;
    border-top: 1px solid var(--border-light);
}

.sidebar-footer .nav-item {
    color: var(--text-muted);
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   TOPBAR
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.topbar {
    height: var(--topbar-height);
    background: var(--bg-card);
    border-bottom: 1px solid var(--border-color);
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 32px;
    position: fixed;
    top: 0;
    left: var(--sidebar-width);
    right: 0;
    z-index: 999;
    backdrop-filter: blur(10px);
    background: rgba(255, 255, 255, 0.92);
}

.topbar-left {
    display: flex;
    align-items: center;
    gap: 16px;
}

.topbar-left .page-title {
    font-size: 18px;
    font-weight: 700;
    color: var(--text-primary);
    letter-spacing: -0.3px;
}

.topbar-left .breadcrumb-text {
    font-size: 12px;
    color: var(--text-muted);
    font-weight: 500;
}

.topbar-right {
    display: flex;
    align-items: center;
    gap: 12px;
}

.topbar-search {
    position: relative;
}

.topbar-search input {
    width: 240px;
    padding: 8px 14px 8px 38px;
    border: 1px solid var(--border-color);
    border-radius: var(--radius-lg);
    font-size: 13px;
    font-family: 'Inter', sans-serif;
    background: var(--bg-page);
    color: var(--text-primary);
    transition: border-color 150ms ease, box-shadow 150ms ease, background-color 150ms ease;
}

.topbar-search input:focus {
    outline: none;
    border-color: var(--primary);
    box-shadow: 0 0 0 3px var(--primary-10);
    background: var(--bg-card);
}

.topbar-search .material-symbols-outlined {
    position: absolute;
    left: 12px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 18px;
    color: var(--text-muted);
}

.topbar-icon-btn {
    width: 38px;
    height: 38px;
    border-radius: 50%;
    border: 1px solid var(--border-color);
    background: transparent;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    color: var(--text-secondary);
    transition: color 150ms ease, background-color 150ms ease, border-color 150ms ease;
    position: relative;
}

.topbar-icon-btn:hover {
    background: var(--primary-10);
    color: var(--primary);
    border-color: var(--primary-20);
}

.topbar-icon-btn .notif-dot {
    position: absolute;
    top: 6px;
    right: 6px;
    width: 8px;
    height: 8px;
    background: var(--primary);
    border-radius: 50%;
    border: 2px solid white;
}

.topbar-avatar {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--primary), var(--primary-dark));
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    font-weight: 700;
    cursor: pointer;
    transition: box-shadow 150ms ease;
}

.topbar-avatar:hover {
    box-shadow: 0 0 0 3px var(--primary-20);
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   CARDS
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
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

/* â”€â”€ KPI Cards â”€â”€ */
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

.kpi-icon {
    width: 46px;
    height: 46px;
    border-radius: var(--radius-md);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
    flex-shrink: 0;
}

.kpi-primary .kpi-icon { background: var(--primary-subtle); color: var(--primary); }
.kpi-success .kpi-icon { background: var(--success-bg); color: var(--success); }
.kpi-warning .kpi-icon { background: var(--warning-bg); color: var(--warning); }
.kpi-info .kpi-icon { background: var(--info-bg); color: var(--info); }
.kpi-danger .kpi-icon { background: var(--danger-bg); color: var(--danger); }

.kpi-content,
.kpi-content-box {
    flex: 1;
    min-width: 0;
    width: 100%;
    overflow: hidden;
}

.kpi-label {
    font-size: 11.5px;
    font-weight: 700;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-bottom: 2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.kpi-value {
    font-size: clamp(1.2rem, 1.6vw, 1.65rem);
    font-weight: 800;
    color: var(--text-primary);
    letter-spacing: -0.5px;
    line-height: 1.2;
    margin-top: 4px;
    margin-bottom: 2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.kpi-sub {
    font-size: 11.5px;
    color: var(--text-muted);
    margin-top: 2px;
    font-weight: 500;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   TABLES
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.table-responsive {
    width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    border-radius: inherit;
}

.table.ss-table,
.ss-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    margin-bottom: 0;
    white-space: nowrap;
}

.table.ss-table > :not(caption) > * > * {
    background-color: transparent;
    border-bottom: 1px solid var(--border-light);
    padding: 14px 16px;
    vertical-align: middle;
    color: var(--text-primary);
    font-size: 13.5px;
}

.ss-table thead th,
.table.ss-table thead th {
    background: var(--bg-page);
    padding: 12px 16px;
    font-size: 11.5px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: var(--text-muted);
    border-bottom: 1px solid var(--border-color);
    text-align: left;
    white-space: nowrap;
}

.ss-table tbody td {
    padding: 14px 16px;
    font-size: 13.5px;
    color: var(--text-primary);
    border-bottom: 1px solid var(--border-light);
    vertical-align: middle;
}

.ss-table tbody tr:hover,
.table.ss-table tbody tr:hover {
    background: var(--primary-10);
}

.ss-table tbody tr:last-child td,
.table.ss-table tbody tr:last-child td {
    border-bottom: none;
}

/* â”€â”€ Badges â”€â”€ */
.ss-badge {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 4px 10px;
    border-radius: 20px;
    font-size: 11.5px;
    font-weight: 600;
    white-space: nowrap;
}

.ss-badge.badge-success {
    background: var(--success-bg);
    color: var(--success);
}

.ss-badge.badge-danger {
    background: var(--danger-bg);
    color: var(--danger);
}

.ss-badge.badge-warning {
    background: var(--warning-bg);
    color: var(--warning);
}

.ss-badge.badge-info {
    background: var(--info-bg);
    color: var(--info);
}

.ss-badge.badge-primary {
    background: var(--primary-subtle);
    color: var(--primary);
}

/* â”€â”€ Action Buttons â”€â”€ */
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

.action-btn:hover {
    border-color: var(--primary-20);
    color: var(--primary);
    background: var(--primary-10);
}

.action-btn.action-danger:hover {
    border-color: rgba(220, 38, 38, 0.2);
    color: var(--danger);
    background: var(--danger-bg);
}

.action-btn:active,
.btn-primary-ss:active,
.btn-outline-ss:active {
    transform: scale(0.97);
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   BUTTONS
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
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

.btn-primary-ss:hover {
    box-shadow: 0 4px 12px rgba(183, 0, 17, 0.35);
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

.btn-outline-ss:hover {
    border-color: var(--primary);
    color: var(--primary);
    background: var(--primary-10);
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   FORMS
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.ss-form-group {
    margin-bottom: 20px;
}

.ss-form-group label {
    display: block;
    font-size: 13px;
    font-weight: 600;
    color: var(--text-primary);
    margin-bottom: 6px;
}

.ss-form-group .form-hint {
    font-size: 11.5px;
    color: var(--text-muted);
    margin-top: 4px;
}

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

.ss-textarea {
    resize: vertical;
    min-height: 80px;
}

.ss-select {
    appearance: none;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 24 24'%3E%3Cpath fill='%2394a3b8' d='M7 10l5 5 5-5z'/%3E%3C/svg%3E");
    background-repeat: no-repeat;
    background-position: right 12px center;
    padding-right: 36px;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   TIMELINE
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.timeline-item {
    display: flex;
    gap: 14px;
    padding: 14px 0;
    border-bottom: 1px solid var(--border-light);
}

.timeline-item:last-child {
    border-bottom: none;
}

.timeline-item:hover {
    background: var(--primary-10);
    margin: 0 -22px;
    padding-left: 22px;
    padding-right: 22px;
    border-radius: var(--radius-sm);
}

.timeline-dot {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    font-size: 18px;
}

.timeline-dot.dot-success {
    background: var(--success-bg);
    color: var(--success);
}

.timeline-dot.dot-danger {
    background: var(--danger-bg);
    color: var(--danger);
}

.timeline-content {
    flex: 1;
    min-width: 0;
}

.timeline-label {
    font-size: 13px;
    font-weight: 600;
    color: var(--text-primary);
}

.timeline-desc {
    font-size: 12.5px;
    color: var(--text-secondary);
    margin-top: 2px;
}

.timeline-meta {
    font-size: 11px;
    color: var(--text-muted);
    margin-top: 4px;
    display: flex;
    gap: 12px;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   PAGE HEADER
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.page-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 24px;
    flex-wrap: wrap;
    gap: 16px;
}

.page-header h1 {
    font-size: 22px;
    font-weight: 800;
    color: var(--text-primary);
    letter-spacing: -0.5px;
}

.page-header .header-actions {
    display: flex;
    gap: 10px;
    align-items: center;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   FILTER BAR
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.filter-bar {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 20px;
    flex-wrap: wrap;
}

.filter-bar .filter-input {
    flex: 1;
    min-width: 200px;
    max-width: 320px;
}

.filter-bar .filter-select {
    min-width: 160px;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   PROFILE PAGE
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.profile-header {
    display: flex;
    align-items: center;
    gap: 24px;
    padding: 32px;
}

.profile-avatar {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--primary), var(--primary-dark));
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 28px;
    font-weight: 800;
    flex-shrink: 0;
    box-shadow: 0 4px 12px rgba(183, 0, 17, 0.3);
}

.profile-info h2 {
    font-size: 22px;
    font-weight: 800;
    color: var(--text-primary);
}

.profile-info .profile-role {
    font-size: 13px;
    color: var(--text-secondary);
    margin-top: 2px;
}

.profile-info .profile-company {
    font-size: 12px;
    color: var(--text-muted);
}

.profile-detail-row {
    display: flex;
    align-items: flex-start;
    gap: 14px;
    padding: 14px 0;
    border-bottom: 1px solid var(--border-light);
}

.profile-detail-row:last-child {
    border-bottom: none;
}

.profile-detail-row .detail-icon {
    width: 36px;
    height: 36px;
    border-radius: var(--radius-sm);
    background: var(--primary-10);
    color: var(--primary);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    flex-shrink: 0;
}

.profile-detail-row .detail-label {
    font-size: 11.5px;
    font-weight: 600;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.profile-detail-row .detail-value {
    font-size: 14px;
    font-weight: 500;
    color: var(--text-primary);
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   HELP / FAQ
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.faq-item {
    border: 1px solid var(--border-color);
    border-radius: var(--radius-md);
    margin-bottom: 12px;
    overflow: hidden;
}

.faq-item:hover {
    box-shadow: var(--shadow-sm);
}

.faq-question {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 16px 20px;
    cursor: pointer;
    background: var(--bg-card);
    font-size: 14px;
    font-weight: 600;
    color: var(--text-primary);
    border: none;
    width: 100%;
    text-align: left;
    transition: background-color 150ms ease;
}

.faq-question:hover {
    background: var(--primary-10);
}

.faq-question .material-symbols-outlined {
    font-size: 20px;
    color: var(--text-muted);
    transition: transform 150ms ease;
}

.faq-item.open .faq-question .material-symbols-outlined {
    transform: rotate(180deg);
}

.faq-answer {
    padding: 0 20px;
    max-height: 0;
    overflow: hidden;
    transition: max-height 150ms ease, padding 150ms ease;
}

.faq-item.open .faq-answer {
    padding: 0 20px 16px;
    max-height: 200px;
}

.faq-answer p {
    font-size: 13.5px;
    color: var(--text-secondary);
    line-height: 1.7;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   CHARTS CONTAINER
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.chart-container {
    position: relative;
    width: 100%;
    height: 280px;
}

.chart-container-sm {
    position: relative;
    width: 100%;
    height: 220px;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   FLASH MESSAGES
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.flash-container {
    position: fixed;
    top: 80px;
    right: 32px;
    z-index: 9999;
    display: flex;
    flex-direction: column;
    gap: 8px;
}

.flash-msg {
    padding: 14px 20px;
    border-radius: var(--radius-md);
    font-size: 13.5px;
    font-weight: 500;
    display: flex;
    align-items: center;
    gap: 10px;
    box-shadow: var(--shadow-lg);
    animation: flashSlideIn 0.3s var(--ease-out);
    min-width: 280px;
}

.flash-msg.flash-success {
    background: var(--success);
    color: white;
}

.flash-msg.flash-danger {
    background: var(--danger);
    color: white;
}

.flash-msg.flash-warning {
    background: var(--warning);
    color: var(--text-primary);
}

@keyframes flashSlideIn {
    from {
        transform: translateX(100%);
        opacity: 0;
    }

    to {
        transform: translateX(0);
        opacity: 1;
    }
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   EMPTY STATE
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.empty-state {
    text-align: center;
    padding: 48px 24px;
    color: var(--text-muted);
}

.empty-state .material-symbols-outlined {
    font-size: 52px;
    margin-bottom: 12px;
    opacity: 0.4;
}

.empty-state h4 {
    font-size: 16px;
    font-weight: 700;
    color: var(--text-secondary);
    margin-bottom: 6px;
}

.empty-state p {
    font-size: 13px;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   MODAL OVERLAY
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.modal-overlay {
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.4);
    backdrop-filter: blur(4px);
    z-index: 10000;
    display: none;
    align-items: center;
    justify-content: center;
    animation: fadeIn 0.2s var(--ease-out);
}

.modal-overlay.show {
    display: flex;
}

.modal-box {
    background: var(--bg-card);
    border-radius: var(--radius-lg);
    width: 90%;
    max-width: 520px;
    box-shadow: var(--shadow-lg);
    animation: scaleIn 0.25s var(--ease-out);
}

.modal-header {
    padding: 20px 24px;
    border-bottom: 1px solid var(--border-light);
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.modal-header h3 {
    font-size: 16px;
    font-weight: 700;
}

.modal-body {
    padding: 24px;
}

.modal-footer {
    padding: 16px 24px;
    border-top: 1px solid var(--border-light);
    display: flex;
    justify-content: flex-end;
    gap: 10px;
}

@keyframes fadeIn {
    from {
        opacity: 0;
    }

    to {
        opacity: 1;
    }
}

@keyframes scaleIn {
    from {
        opacity: 0;
        transform: scale(0.95);
    }

    to {
        opacity: 1;
        transform: scale(1);
    }
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   STOCK STATUS INDICATOR
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.stock-indicator {
    display: flex;
    align-items: center;
    gap: 6px;
}

.stock-indicator .stock-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
}

.stock-dot.stock-ok {
    background: var(--success);
}

.stock-dot.stock-low {
    background: var(--warning);
}

.stock-dot.stock-critical {
    background: var(--danger);
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   RESPONSIVE
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
@media (max-width: 768px) {
    .sidebar {
        transform: translateX(-100%);
    }

    .sidebar.open {
        transform: translateX(0);
    }

    .main-area {
        margin-left: 0;
        width: 100%;
        max-width: 100%;
    }

    .topbar {
        left: 0;
        width: 100%;
        max-width: 100%;
        padding: 0 16px;
    }

    .content-wrapper {
        padding: 20px 16px;
        width: 100%;
        max-width: 100%;
    }

    .topbar-search {
        display: none;
    }

    .kpi-value {
        font-size: 1.35rem;
    }
}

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

@media (max-width: 576px) {
    .page-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 12px;
    }

    .page-header .header-actions {
        width: 100%;
    }

    .page-header .header-actions .btn-primary-ss,
    .page-header .header-actions .btn-outline-ss {
        width: 100%;
        justify-content: center;
    }

    .filter-bar {
        flex-direction: column;
        align-items: stretch;
    }

    .filter-bar .filter-input,
    .filter-bar .filter-select {
        max-width: 100%;
        width: 100%;
    }
}


/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   TOPBAR USER & LOGOUT
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.topbar-user {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    padding: 4px 10px 4px 4px;
    border-radius: 999px;
    border: 1px solid var(--border-color);
    background: var(--bg-page);
    transition: border-color 150ms ease, background-color 150ms ease;
}

.topbar-user:hover {
    border-color: var(--primary-20);
    background: var(--primary-subtle);
}

.topbar-user-info {
    display: flex;
    flex-direction: column;
    line-height: 1.2;
}

.topbar-user-name {
    font-size: 12.5px;
    font-weight: 700;
    color: var(--text-primary);
}

.topbar-role-badge {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.4px;
}

.topbar-role-badge.role-admin {
    color: var(--primary);
}

.topbar-role-badge.role-petugas {
    color: var(--info);
}

.topbar-logout-btn {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    height: 38px;
    padding: 0 12px;
    border-radius: var(--radius-sm);
    border: 1px solid var(--border-color);
    background: var(--bg-card);
    color: var(--text-secondary);
    font-size: 13px;
    font-weight: 600;
    transition: color 150ms ease, background-color 150ms ease, border-color 150ms ease;
}

.topbar-logout-btn:hover {
    border-color: rgba(220, 38, 38, 0.3);
    background: var(--danger-bg);
    color: var(--danger);
}

.topbar-logout-btn .material-symbols-outlined {
    font-size: 18px;
}

/* â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
   LOGIN PAGE & 403 PAGE
   â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â• */
.login-body {
    min-height: 100vh;
    background:
        radial-gradient(circle at 12% 18%, rgba(183, 0, 17, 0.10) 0%, transparent 45%),
        radial-gradient(circle at 88% 82%, rgba(220, 38, 38, 0.08) 0%, transparent 45%),
        var(--bg-page);
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 24px 16px;
}

.login-wrapper {
    width: 100%;
    max-width: 430px;
}

.login-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-top: 4px solid var(--primary);
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-lg);
    padding: 36px 32px 28px;
}

.login-header {
    text-align: center;
    margin-bottom: 24px;
}

.login-brand-icon {
    width: 64px;
    height: 64px;
    margin: 0 auto 14px;
    border-radius: var(--radius-md);
    background: #e80018;
    color: var(--text-white);
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    box-shadow: 0 6px 16px rgba(183, 0, 17, 0.28);
}

.login-brand-icon .material-symbols-outlined {
    font-size: 28px;
}

.login-title {
    font-size: 22px;
    font-weight: 800;
    color: var(--text-primary);
    letter-spacing: -0.4px;
    margin-bottom: 4px;
}

.login-subtitle {
    font-size: 13.5px;
    color: var(--text-secondary);
}

.login-alerts {
    display: flex;
    flex-direction: column;
    gap: 8px;
    margin-bottom: 20px;
}

.login-alert {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 11px 14px;
    border-radius: var(--radius-sm);
    font-size: 13px;
    font-weight: 500;
    border: 1px solid transparent;
}

.login-alert .material-symbols-outlined {
    font-size: 19px;
    flex-shrink: 0;
}

.login-alert-danger {
    background: var(--danger-bg);
    color: var(--danger);
    border-color: rgba(220, 38, 38, 0.25);
}

.login-alert-warning {
    background: var(--warning-bg);
    color: #92400e;
    border-color: rgba(245, 158, 11, 0.3);
}

.login-alert-success {
    background: var(--success-bg);
    color: var(--success);
    border-color: rgba(22, 163, 74, 0.25);
}

.login-input {
    font-size: max(1rem, 14px);
    min-height: 46px;
}

.login-input:focus-visible,
.password-toggle-btn:focus-visible,
.login-submit-btn:focus-visible {
    outline: 2px solid var(--primary);
    outline-offset: 2px;
}

.password-input-wrap {
    position: relative;
}

.password-field {
    padding-right: 48px;
}

.password-toggle-btn {
    position: absolute;
    right: 6px;
    top: 50%;
    transform: translateY(-50%);
    width: 38px;
    height: 38px;
    border: none;
    border-radius: var(--radius-sm);
    background: transparent;
    color: var(--text-secondary);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: color 150ms ease, background-color 150ms ease;
}

.password-toggle-btn:hover {
    color: var(--primary);
    background: var(--primary-10);
}

.login-submit-btn {
    width: 100%;
    min-height: 48px;
    justify-content: center;
    font-size: 14.5px;
    margin-top: 6px;
}

.login-footer {
    margin-top: 24px;
    padding-top: 16px;
    border-top: 1px solid var(--border-light);
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    font-size: 12px;
    color: var(--text-muted);
}

.forbidden-icon-wrap {
    width: 68px;
    height: 68px;
    margin: 0 auto 16px;
    border-radius: 50%;
    background: var(--danger-bg);
    color: var(--danger);
    display: flex;
    align-items: center;
    justify-content: center;
}

.forbidden-icon-wrap .material-symbols-outlined {
    font-size: 36px;
}

@media (max-width: 576px) {
    .login-card {
        padding: 28px 20px 22px;
    }

    .topbar-user {
        padding: 2px;
        border: none;
        background: transparent;
    }

    .topbar-logout-btn {
        padding: 0 10px;
    }
}

```
