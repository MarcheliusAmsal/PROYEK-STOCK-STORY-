# Page dependency trees

There are no frontend imports: Flask renders one Jinja template per route. Shared local dependency for signed-in pages is `templates/base.html` plus `static/css/style.css`.

## `/dashboard` (Dashboard)

Entry: `templates/dashboard.html` via `app.py::dashboard`

- `templates/base.html` (sidebar, top bar, flash messages, global scripts)
- `static/css/style.css` (layout, KPI cards, panels, charts, responsive rules)
- Chart.js 4.4.4 CDN (line and doughnut charts)
- `app.py` data passed: `kpi`, `timeline`, `chart_data`, `kategori_data`

## `/data-barang` (Data Barang)

Entry: `templates/data_barang.html` via `app.py::data_barang`

- `templates/base.html`
- `static/css/style.css` (filters, form fields, cards, table, badges, modal)
- `app.py` data passed: `barang_list`, `categories`, `search`, `kategori`
- Admin-only delete dialog and edit/create links are conditionally rendered by role.

## `/profil` (Profil Saya)

Entry: `templates/profil.html` via `app.py::profil`

- `templates/base.html`
- `static/css/style.css` (profile header/avatar, detail rows, form fields)
- `app.py` data passed: authenticated user row from `users`
- Profile editing uses a POST to `/profil`; username, password, and role are not editable here.
