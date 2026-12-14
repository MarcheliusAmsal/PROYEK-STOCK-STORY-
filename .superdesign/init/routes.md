# Routes

Routes are registered in `app.py`. Protected pages use the shared Jinja shell in `templates/base.html`.

| URL | Endpoint | Template | Purpose |
| --- | --- | --- | --- |
| `/login` | `login` | `templates/login.html` | Sign in |
| `/dashboard` | `dashboard` | `templates/dashboard.html` | Inventory KPIs, charts, recent activity |
| `/data-barang` | `data_barang` | `templates/data_barang.html` | Search/filter inventory and admin actions |
| `/tambah-barang` | `tambah_barang` | `templates/tambah_barang.html` | Create inventory item (admin) |
| `/edit-barang/<id>` | `edit_barang` | `templates/edit_barang.html` | Edit inventory item (admin) |
| `/barang-masuk` | `barang_masuk` | `templates/barang_masuk.html` | Record inbound stock |
| `/barang-keluar` | `barang_keluar` | `templates/barang_keluar.html` | Record outbound stock |
| `/riwayat` | `riwayat` | `templates/riwayat.html` | Transaction history and type/search filters |
| `/laporan` | `laporan` | `templates/laporan.html` | Inventory report and category chart |
| `/profil` | `profil` | `templates/profil.html` | View and update the signed-in user's profile |
| `/bantuan` | `bantuan` | `templates/bantuan.html` | FAQ/help |

The signed-in shell contains the fixed sidebar, top bar, main content region, flash messages, and Bootstrap bundle. Data is rendered server-side by Flask/Jinja; Chart.js enhances dashboard/report canvases.
