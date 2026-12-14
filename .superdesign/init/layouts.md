# Shared layout source

## App shell — `templates/base.html`

This full template renders the shared signed-in layout and inserts route content through the Jinja `content` block.

```html
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="StockStory - Sistem Manajemen Inventaris Modern">
    <title>{{ page_title | default('StockStory') }} â€” StockStory</title>
    <link rel="icon" type="image/png" href="{{ url_for('static', filename='img/favicon.png') }}">

    <!-- Google Fonts: Inter -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">

    <!-- Material Symbols Outlined -->
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200&display=swap">

    <!-- Bootstrap 5 CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

    <!-- Custom CSS -->
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">

    {% block head_extra %}{% endblock %}
</head>
<body>
    <div class="app-wrapper">

        <!-- â•â•â• SIDEBAR â•â•â• -->
        <aside class="sidebar" id="sidebar">
            <!-- Brand -->
            <div class="sidebar-brand">
                <div class="brand-icon">
                    <img src="{{ url_for('static', filename='img/logo.png') }}" alt="Logo StockStory" class="brand-logo-img">
                </div>
                <div class="brand-text">
                    <span class="brand-name">StockStory</span>
                    <span class="brand-sub">Inventory System</span>
                </div>
            </div>

            <!-- Navigation -->
            <nav class="sidebar-nav">
                <div class="nav-section-label">Menu Utama</div>

                <a href="{{ url_for('dashboard') }}" class="nav-item {{ 'active' if page_title == 'Dashboard' }}">
                    <span class="material-symbols-outlined">dashboard</span>
                    Dashboard
                </a>

                <a href="{{ url_for('data_barang') }}" class="nav-item {{ 'active' if page_title == 'Data Barang' }}">
                    <span class="material-symbols-outlined">inventory</span>
                    Data Barang
                </a>

                <a href="{{ url_for('barang_masuk') }}" class="nav-item {{ 'active' if page_title == 'Barang Masuk' }}">
                    <span class="material-symbols-outlined">move_to_inbox</span>
                    Barang Masuk
                </a>

                <a href="{{ url_for('barang_keluar') }}" class="nav-item {{ 'active' if page_title == 'Barang Keluar' }}">
                    <span class="material-symbols-outlined">outbox</span>
                    Barang Keluar
                </a>

                <div class="nav-section-label">Laporan</div>

                <a href="{{ url_for('riwayat') }}" class="nav-item {{ 'active' if page_title == 'Riwayat Transaksi' }}">
                    <span class="material-symbols-outlined">history</span>
                    Riwayat Transaksi
                </a>

                {% if session.get('role') == 'admin' %}
                <a href="{{ url_for('laporan') }}" class="nav-item {{ 'active' if page_title == 'Laporan Inventaris' }}">
                    <span class="material-symbols-outlined">assessment</span>
                    Laporan Inventaris
                </a>
                {% endif %}

                <div class="nav-section-label">Pengaturan</div>

                <a href="{{ url_for('profil') }}" class="nav-item {{ 'active' if page_title == 'Profil' }}">
                    <span class="material-symbols-outlined">person</span>
                    Profil
                </a>

                <a href="{{ url_for('bantuan') }}" class="nav-item {{ 'active' if page_title == 'Bantuan' }}">
                    <span class="material-symbols-outlined">help</span>
                    Bantuan
                </a>
            </nav>

            <!-- Sidebar Footer -->
            <div class="sidebar-footer">
                <a href="{{ url_for('logout') }}" class="nav-item">
                    <span class="material-symbols-outlined">logout</span>
                    Keluar
                </a>
            </div>
        </aside>

        <!-- â•â•â• MAIN AREA â•â•â• -->
        <div class="main-area">

            <!-- â”€â”€ TOPBAR â”€â”€ -->
            <header class="topbar">
                <div class="topbar-left">
                    <button class="topbar-icon-btn d-md-none" id="sidebarToggle" aria-label="Toggle sidebar">
                        <span class="material-symbols-outlined">menu</span>
                    </button>
                    <div>
                        <div class="page-title">{{ page_title | default('StockStory') }}</div>
                        <div class="breadcrumb-text">StockStory / {{ page_title | default('Home') }}</div>
                    </div>
                </div>
                <div class="topbar-right">
                    <div class="topbar-search d-none d-md-block">
                        <span class="material-symbols-outlined">search</span>
                        <input type="text" placeholder="Cari sesuatu..." aria-label="Search">
                    </div>
                    <button class="topbar-icon-btn" aria-label="Notifications">
                        <span class="material-symbols-outlined">notifications</span>
                        <span class="notif-dot"></span>
                    </button>
                    <a href="{{ url_for('profil') }}" class="topbar-user" title="Profil {{ session.get('nama', '') }}">
                        <span class="topbar-avatar">{{ session.get('inisial', 'U') }}</span>
                        <span class="topbar-user-info d-none d-sm-flex">
                            <span class="topbar-user-name">{{ session.get('nama', 'Pengguna') }}</span>
                            <span class="topbar-role-badge role-{{ session.get('role', 'petugas') }}">{{ session.get('role', '') | upper }}</span>
                        </span>
                    </a>
                    <a href="{{ url_for('logout') }}" class="topbar-logout-btn" title="Logout" aria-label="Logout">
                        <span class="material-symbols-outlined">logout</span>
                        <span class="d-none d-lg-inline">Logout</span>
                    </a>
                </div>
            </header>

            <!-- â”€â”€ CONTENT â”€â”€ -->
            <main class="content-wrapper">
                {% block content %}{% endblock %}
            </main>
        </div>
    </div>

    <!-- Flash Messages -->
    {% with messages = get_flashed_messages(with_categories=true) %}
    {% if messages %}
    <div class="flash-container" id="flashContainer">
        {% for category, message in messages %}
        <div class="flash-msg flash-{{ category }}">
            <span class="material-symbols-outlined">
                {% if category == 'success' %}check_circle{% elif category == 'danger' %}error{% else %}warning{% endif %}
            </span>
            {{ message }}
        </div>
        {% endfor %}
    </div>
    {% endif %}
    {% endwith %}

    <!-- Bootstrap 5 JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

    <!-- Global JS -->
    <script>
        // Sidebar toggle (mobile)
        document.getElementById('sidebarToggle')?.addEventListener('click', () => {
            document.getElementById('sidebar').classList.toggle('open');
        });

        // Auto-dismiss flash messages
        setTimeout(() => {
            const fc = document.getElementById('flashContainer');
            if (fc) {
                fc.remove();
            }
        }, 4000);
    </script>

    {% block scripts %}{% endblock %}
</body>
</html>

```
