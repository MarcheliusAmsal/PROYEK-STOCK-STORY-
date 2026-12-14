"""
StockStory - Inventory Dashboard
Flask Application with MySQL persistence, authentication, RBAC, and JWT API.
"""
import json
import os
import re
import uuid
from datetime import date, datetime, timedelta, timezone
from functools import wraps

import jwt
from dotenv import load_dotenv
from flask import Flask, flash, g, jsonify, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

from db import get_connection

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, '.env'))

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')
JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY')

if not app.secret_key or not JWT_SECRET_KEY:
    raise RuntimeError('SECRET_KEY dan JWT_SECRET_KEY harus diatur di file .env')

# ───────────────────────────────────────────
# STATIC REFERENCE DATA
# ───────────────────────────────────────────

CATEGORIES = ['Elektronik', 'Makanan', 'Minuman', 'Pakaian', 'Alat Tulis', 'Peralatan', 'Lainnya']

FAQ_LIST = [
    {
        'q': 'Bagaimana cara menambah barang baru?',
        'a': 'Buka menu "Data Barang" di sidebar, lalu klik tombol "+ Tambah Barang". Isi formulir yang tersedia dan klik "Simpan".',
    },
    {
        'q': 'Bagaimana cara mencatat barang masuk?',
        'a': 'Buka menu "Barang Masuk" di sidebar, lalu klik "+ Catat Barang Masuk". Pilih barang, isi jumlah, dan simpan.',
    },
    {
        'q': 'Bagaimana cara melihat laporan inventaris?',
        'a': 'Buka menu "Laporan" di sidebar. Anda dapat memfilter berdasarkan periode, kategori, dan mengunduh laporan dalam format PDF atau Excel.',
    },
    {
        'q': 'Apa itu stok minimum?',
        'a': 'Stok minimum adalah batas terendah stok barang. Jika stok di bawah batas ini, sistem akan memberikan peringatan agar Anda segera melakukan restock.',
    },
    {
        'q': 'Bagaimana cara mengedit data barang?',
        'a': 'Buka menu "Data Barang", cari barang yang ingin diedit, lalu klik ikon edit (pensil) di kolom aksi.',
    },
    {
        'q': 'Bagaimana cara mengekspor data?',
        'a': 'Pada setiap halaman tabel, terdapat tombol "Ekspor" yang memungkinkan Anda mengunduh data dalam format CSV, Excel, atau PDF.',
    },
]

ITEM_COLUMNS = (
    'id, kode, nama, kategori, stok, satuan, harga, lokasi, stok_min, gambar, deskripsi'
)

# ───────────────────────────────────────────
# DATABASE HELPERS
# ───────────────────────────────────────────


def fetch_one(sql, params=()):
    """Execute a SELECT query and return a single row dictionary or None."""
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            return cursor.fetchone()


def fetch_all(sql, params=()):
    """Execute a SELECT query and return a list of row dictionaries."""
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            return cursor.fetchall()


def format_tanggal(value):
    if isinstance(value, (datetime, date)):
        return value.strftime('%Y-%m-%d')
    return str(value)[:10] if value else ''


def record_transaction(cursor, tipe, barang, jumlah, keterangan, petugas, user_id=None):
    """Insert a stock movement transaction and assign sequential TRX code."""
    temp_kode = f"TMP-{uuid.uuid4().hex[:12]}"
    tanggal = datetime.now().strftime('%Y-%m-%d')
    cursor.execute(
        """
        INSERT INTO transactions (
            kode_transaksi, tipe, item_id, user_id,
            barang_nama, barang_kode, kategori, jumlah, satuan,
            tanggal, keterangan, petugas
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (
            temp_kode,
            tipe,
            barang['id'],
            user_id,
            barang['nama'],
            barang['kode'],
            barang['kategori'],
            jumlah,
            barang['satuan'],
            tanggal,
            keterangan,
            petugas,
        ),
    )
    trx_id = cursor.lastrowid
    kode_trx = f"TRX-{str(trx_id).zfill(4)}"
    cursor.execute(
        "UPDATE transactions SET kode_transaksi = %s WHERE id = %s",
        (kode_trx, trx_id),
    )
    return kode_trx


# ───────────────────────────────────────────
# AUTHENTICATION & AUTHORIZATION HELPERS
# ───────────────────────────────────────────


def find_user(identifier):
    """Find user record by username or email (case-insensitive) from MySQL."""
    if not identifier:
        return None
    key = identifier.strip().lower()
    return fetch_one(
        "SELECT * FROM users WHERE LOWER(username) = %s OR LOWER(email) = %s LIMIT 1",
        (key, key),
    )


def get_session_user():
    """Return the currently logged-in user row from MySQL, or None."""
    username = session.get('username')
    if not username:
        return None
    return fetch_one("SELECT * FROM users WHERE username = %s LIMIT 1", (username,))


def login_required(f):
    """Ensure user has an active authenticated session."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user = get_session_user()
        if not user:
            session.clear()
            flash('Silakan login terlebih dahulu untuk mengakses halaman ini.', 'warning')
            return redirect(url_for('login', next=request.path))
        return f(*args, **kwargs)
    return decorated_function


def role_required(*roles):
    """Restrict route access to users whose role is in `roles`."""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            user = get_session_user()
            if not user:
                session.clear()
                flash('Silakan login terlebih dahulu untuk mengakses halaman ini.', 'warning')
                return redirect(url_for('login', next=request.path))
            if user['role'] not in roles:
                flash('Akses ditolak! Anda tidak memiliki izin untuk mengakses fitur tersebut.', 'warning')
                return render_template('403.html', page_title='Akses Ditolak'), 403
            return f(*args, **kwargs)
        return decorated_function
    return decorator


def jwt_required(f):
    """Validate Bearer JWT token on API endpoints."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get('Authorization', '')
        if not auth_header.startswith('Bearer '):
            return jsonify({'error': 'Token tidak ditemukan. Gunakan header Authorization: Bearer <token>'}), 401

        token = auth_header.split(' ', 1)[1].strip()
        if not token:
            return jsonify({'error': 'Token kosong atau format header tidak valid'}), 401

        try:
            payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token sudah kedaluwarsa'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Token tidak valid'}), 401

        g.jwt_user = payload
        return f(*args, **kwargs)
    return decorated_function


# ───────────────────────────────────────────
# HELPER FUNCTIONS
# ───────────────────────────────────────────


def get_kpi():
    """Calculate KPI data for dashboard from MySQL."""
    item_stats = fetch_one(
        """
        SELECT
            COUNT(*) AS total_barang,
            COALESCE(SUM(stok), 0) AS total_stok,
            COALESCE(SUM(stok * harga), 0) AS total_nilai,
            COALESCE(SUM(CASE WHEN stok <= stok_min THEN 1 ELSE 0 END), 0) AS stok_rendah
        FROM items
        """
    )
    month_start = datetime.now().strftime('%Y-%m-01')
    trx_stats = fetch_one(
        """
        SELECT
            COALESCE(SUM(CASE WHEN tipe = 'masuk' THEN 1 ELSE 0 END), 0) AS masuk_bulan_ini,
            COALESCE(SUM(CASE WHEN tipe = 'keluar' THEN 1 ELSE 0 END), 0) AS keluar_bulan_ini
        FROM transactions
        WHERE tanggal >= %s
        """,
        (month_start,),
    )

    return {
        'total_barang': int(item_stats['total_barang']),
        'total_stok': int(item_stats['total_stok']),
        'total_nilai': int(item_stats['total_nilai']),
        'stok_rendah': int(item_stats['stok_rendah']),
        'masuk_bulan_ini': int(trx_stats['masuk_bulan_ini']),
        'keluar_bulan_ini': int(trx_stats['keluar_bulan_ini']),
    }


def get_timeline():
    """Get recent activity timeline from MySQL."""
    rows = fetch_all(
        """
        SELECT tipe, jumlah, satuan, barang_nama, petugas,
               tanggal
        FROM transactions
        ORDER BY tanggal DESC, id DESC
        LIMIT 10
        """
    )
    timeline = []
    for t in rows:
        icon = 'arrow_downward' if t['tipe'] == 'masuk' else 'arrow_upward'
        color = 'success' if t['tipe'] == 'masuk' else 'danger'
        label = 'Barang Masuk' if t['tipe'] == 'masuk' else 'Barang Keluar'
        timeline.append({
            'icon': icon,
            'color': color,
            'label': label,
            'desc': f"{t['jumlah']} {t['satuan']} {t['barang_nama']}",
            'petugas': t['petugas'],
            'tanggal': format_tanggal(t['tanggal']),
        })
    return timeline


def get_chart_data():
    """Generate 7-day stock movement chart data from MySQL."""
    start_day = (datetime.now() - timedelta(days=6)).strftime('%Y-%m-%d')
    rows = fetch_all(
        """
        SELECT tanggal, tipe,
               COALESCE(SUM(jumlah), 0) AS total_qty
        FROM transactions
        WHERE tanggal >= %s
        GROUP BY tanggal, tipe
        """,
        (start_day,),
    )
    totals = {}
    for row in rows:
        key = (format_tanggal(row['tanggal']), row['tipe'])
        totals[key] = totals.get(key, 0) + int(row['total_qty'])

    labels = []
    masuk_data = []
    keluar_data = []
    for i in range(6, -1, -1):
        d = datetime.now() - timedelta(days=i)
        labels.append(d.strftime('%d %b'))
        day_str = d.strftime('%Y-%m-%d')
        masuk_data.append(totals.get((day_str, 'masuk'), 0))
        keluar_data.append(totals.get((day_str, 'keluar'), 0))
    return {'labels': labels, 'masuk': masuk_data, 'keluar': keluar_data}


def get_kategori_data():
    """Generate per-category stock data for pie chart from MySQL."""
    rows = fetch_all(
        """
        SELECT kategori, COALESCE(SUM(stok), 0) AS total_stok
        FROM items
        GROUP BY kategori
        ORDER BY MIN(id) ASC
        """
    )
    return {
        'labels': [r['kategori'] for r in rows],
        'data': [int(r['total_stok']) for r in rows],
    }


def format_rupiah(value):
    """Format number as Rupiah string."""
    return f"Rp {value:,.0f}".replace(',', '.')


app.jinja_env.filters['rupiah'] = format_rupiah

# ───────────────────────────────────────────
# AUTH ROUTES
# ───────────────────────────────────────────


@app.route('/login', methods=['GET', 'POST'])
def login():
    if get_session_user():
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        username_input = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user = find_user(username_input)

        if user and check_password_hash(user['password_hash'], password):
            session.clear()
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['nama'] = user['nama']
            session['role'] = user['role']
            session['inisial'] = user['avatar_initial']
            flash(f"Selamat datang, {user['nama']}!", 'success')

            next_url = request.args.get('next', '')
            if next_url and next_url.startswith('/') and not next_url.startswith('//'):
                return redirect(next_url)
            return redirect(url_for('dashboard'))

        flash('Username atau password salah. Silakan coba lagi.', 'danger')
        return render_template('login.html', username=username_input)

    return render_template('login.html', username='')


@app.route('/logout')
def logout():
    session.clear()
    flash('Anda telah berhasil keluar dari sistem.', 'success')
    return redirect(url_for('login'))


# ───────────────────────────────────────────
# ROUTES
# ───────────────────────────────────────────


@app.route('/')
@login_required
def index():
    return redirect(url_for('dashboard'))


@app.route('/dashboard')
@login_required
def dashboard():
    kpi = get_kpi()
    timeline = get_timeline()
    chart_data = get_chart_data()
    kategori_data = get_kategori_data()
    return render_template('dashboard.html',
                           kpi=kpi,
                           timeline=timeline,
                           chart_data=json.dumps(chart_data),
                           kategori_data=json.dumps(kategori_data),
                           page_title='Dashboard')


@app.route('/data-barang')
@login_required
def data_barang():
    search = request.args.get('search', '').strip().lower()
    kategori = request.args.get('kategori', '').strip()

    categories = fetch_all(
        """
        SELECT DISTINCT TRIM(kategori) AS kategori
        FROM items
        WHERE kategori IS NOT NULL AND TRIM(kategori) <> ''
        ORDER BY kategori
        """
    )

    sql = f"SELECT {ITEM_COLUMNS} FROM items WHERE 1=1"
    params = []
    if search:
        like_term = f"%{search}%"
        sql += " AND (LOWER(nama) LIKE %s OR LOWER(kode) LIKE %s)"
        params.extend([like_term, like_term])
    if kategori:
        sql += " AND LOWER(TRIM(kategori)) = LOWER(%s)"
        params.append(kategori)
    sql += " ORDER BY id ASC"

    filtered = fetch_all(sql, tuple(params))
    return render_template('data_barang.html',
                           barang_list=filtered,
                           categories=[row['kategori'] for row in categories],
                           search=search,
                           kategori=kategori,
                           page_title='Data Barang')


@app.route('/tambah-barang', methods=['GET', 'POST'])
@login_required
@role_required('admin')
def tambah_barang():
    if request.method == 'POST':
        try:
            stok = int(request.form.get('stok', 0))
            harga = int(request.form.get('harga', 0))
            stok_min = int(request.form.get('stok_min', 0))
        except ValueError:
            flash('Input stok, harga, dan stok minimum harus berupa angka!', 'danger')
            return render_template('tambah_barang.html',
                                   categories=CATEGORIES,
                                   page_title='Tambah Barang')

        nama = request.form.get('nama', '').strip()
        kategori = request.form.get('kategori', '').strip()
        satuan = request.form.get('satuan', '').strip()
        lokasi = request.form.get('lokasi', '').strip()
        deskripsi = request.form.get('deskripsi', '').strip()
        temp_kode = f"TMP-{uuid.uuid4().hex[:12]}"

        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO items (
                        kode, nama, kategori, stok, satuan, harga,
                        lokasi, stok_min, gambar, deskripsi
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (temp_kode, nama, kategori, stok, satuan, harga, lokasi, stok_min, '', deskripsi),
                )
                new_id = cursor.lastrowid
                new_kode = f"BRG-{str(new_id).zfill(3)}"
                cursor.execute(
                    "UPDATE items SET kode = %s WHERE id = %s",
                    (new_kode, new_id),
                )

        flash('Barang berhasil ditambahkan!', 'success')
        return redirect(url_for('data_barang'))
    return render_template('tambah_barang.html',
                           categories=CATEGORIES,
                           page_title='Tambah Barang')


@app.route('/edit-barang/<int:barang_id>', methods=['GET', 'POST'])
@login_required
@role_required('admin')
def edit_barang(barang_id):
    barang = fetch_one(f"SELECT {ITEM_COLUMNS} FROM items WHERE id = %s", (barang_id,))
    if not barang:
        flash('Barang tidak ditemukan!', 'danger')
        return redirect(url_for('data_barang'))

    if request.method == 'POST':
        try:
            stok = int(request.form.get('stok', barang['stok']))
            harga = int(request.form.get('harga', barang['harga']))
            stok_min = int(request.form.get('stok_min', barang['stok_min']))
        except ValueError:
            flash('Input stok, harga, dan stok minimum harus berupa angka!', 'danger')
            return render_template('edit_barang.html',
                                   barang=barang,
                                   categories=CATEGORIES,
                                   page_title='Edit Barang')

        nama = request.form.get('nama', barang['nama'])
        kategori = request.form.get('kategori', barang['kategori'])
        satuan = request.form.get('satuan', barang['satuan'])
        lokasi = request.form.get('lokasi', barang['lokasi'])
        deskripsi = request.form.get('deskripsi', barang['deskripsi'])

        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE items
                    SET nama = %s, kategori = %s, stok = %s, satuan = %s,
                        harga = %s, lokasi = %s, stok_min = %s, deskripsi = %s
                    WHERE id = %s
                    """,
                    (nama, kategori, stok, satuan, harga, lokasi, stok_min, deskripsi, barang_id),
                )

        flash('Barang berhasil diperbarui!', 'success')
        return redirect(url_for('data_barang'))
    return render_template('edit_barang.html',
                           barang=barang,
                           categories=CATEGORIES,
                           page_title='Edit Barang')


@app.route('/hapus-barang/<int:barang_id>')
@login_required
@role_required('admin')
def hapus_barang(barang_id):
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM items WHERE id = %s", (barang_id,))
            if cursor.rowcount == 0:
                flash('Barang tidak ditemukan!', 'danger')
                return redirect(url_for('data_barang'))
    flash('Barang berhasil dihapus!', 'success')
    return redirect(url_for('data_barang'))


@app.route('/barang-masuk', methods=['GET', 'POST'])
@login_required
def barang_masuk():
    if request.method == 'POST':
        try:
            barang_id = int(request.form.get('barang_id', 0))
            jumlah = int(request.form.get('jumlah', 0))
        except ValueError:
            barang_id = 0
            jumlah = 0

        barang = fetch_one(f"SELECT {ITEM_COLUMNS} FROM items WHERE id = %s", (barang_id,))
        if barang and jumlah > 0:
            keterangan = request.form.get('keterangan', '')
            petugas = session.get('nama', 'Petugas')
            user_id = session.get('user_id')

            with get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(
                        "UPDATE items SET stok = stok + %s WHERE id = %s",
                        (jumlah, barang_id),
                    )
                    record_transaction(cursor, 'masuk', barang, jumlah, keterangan, petugas, user_id)

            flash(f'{jumlah} {barang["satuan"]} {barang["nama"]} berhasil ditambahkan ke stok!', 'success')
            return redirect(url_for('barang_masuk'))
        else:
            flash('Data tidak valid!', 'danger')

    barang_list = fetch_all(f"SELECT {ITEM_COLUMNS} FROM items ORDER BY id ASC")
    masuk_list = fetch_all(
        """
        SELECT id, kode_transaksi, tipe, item_id AS barang_id,
               barang_nama, barang_kode, kategori, jumlah, satuan,
               tanggal,
               keterangan, petugas
        FROM transactions
        WHERE tipe = 'masuk'
        ORDER BY tanggal DESC, id DESC
        LIMIT 20
        """
    )
    for row in masuk_list:
        row['tanggal'] = format_tanggal(row['tanggal'])
    return render_template('barang_masuk.html',
                           barang_list=barang_list,
                           masuk_list=masuk_list,
                           page_title='Barang Masuk')


@app.route('/barang-keluar', methods=['GET', 'POST'])
@login_required
def barang_keluar():
    if request.method == 'POST':
        try:
            barang_id = int(request.form.get('barang_id', 0))
            jumlah = int(request.form.get('jumlah', 0))
        except ValueError:
            barang_id = 0
            jumlah = 0

        barang = fetch_one(f"SELECT {ITEM_COLUMNS} FROM items WHERE id = %s", (barang_id,))
        if barang and jumlah > 0:
            keterangan = request.form.get('keterangan', '')
            petugas = session.get('nama', 'Petugas')
            user_id = session.get('user_id')

            with get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(
                        "UPDATE items SET stok = stok - %s WHERE id = %s AND stok >= %s",
                        (jumlah, barang_id, jumlah),
                    )
                    if cursor.rowcount > 0:
                        record_transaction(cursor, 'keluar', barang, jumlah, keterangan, petugas, user_id)
                        flash(f'{jumlah} {barang["satuan"]} {barang["nama"]} berhasil dikeluarkan dari stok!', 'success')
                        return redirect(url_for('barang_keluar'))

        flash('Data tidak valid atau stok tidak mencukupi!', 'danger')

    barang_list = fetch_all(f"SELECT {ITEM_COLUMNS} FROM items ORDER BY id ASC")
    keluar_list = fetch_all(
        """
        SELECT id, kode_transaksi, tipe, item_id AS barang_id,
               barang_nama, barang_kode, kategori, jumlah, satuan,
               tanggal,
               keterangan, petugas
        FROM transactions
        WHERE tipe = 'keluar'
        ORDER BY tanggal DESC, id DESC
        LIMIT 20
        """
    )
    for row in keluar_list:
        row['tanggal'] = format_tanggal(row['tanggal'])
    return render_template('barang_keluar.html',
                           barang_list=barang_list,
                           keluar_list=keluar_list,
                           page_title='Barang Keluar')


@app.route('/riwayat')
@login_required
def riwayat():
    tipe = request.args.get('tipe', '')
    search = request.args.get('search', '').lower()

    sql = """
        SELECT id, kode_transaksi, tipe, item_id AS barang_id,
               barang_nama, barang_kode, kategori, jumlah, satuan,
               tanggal,
               keterangan, petugas
        FROM transactions
        WHERE 1=1
    """
    params = []
    if tipe:
        sql += " AND tipe = %s"
        params.append(tipe)
    if search:
        like_term = f"%{search}%"
        sql += " AND (LOWER(barang_nama) LIKE %s OR LOWER(kode_transaksi) LIKE %s)"
        params.extend([like_term, like_term])
    sql += " ORDER BY tanggal DESC, id DESC"

    filtered = fetch_all(sql, tuple(params))
    for row in filtered:
        row['tanggal'] = format_tanggal(row['tanggal'])
    return render_template('riwayat.html',
                           transactions=filtered,
                           tipe=tipe,
                           search=search,
                           page_title='Riwayat Transaksi')


@app.route('/laporan')
@login_required
@role_required('admin')
def laporan():
    kpi = get_kpi()
    kategori_data = get_kategori_data()

    cat_rows = fetch_all(
        """
        SELECT kategori,
               COUNT(*) AS jumlah_item,
               COALESCE(SUM(stok), 0) AS total_stok,
               COALESCE(SUM(stok * harga), 0) AS total_nilai
        FROM items
        GROUP BY kategori
        """
    )
    cat_row_map = {
        r['kategori']: {
            'kategori': r['kategori'],
            'jumlah_item': int(r['jumlah_item']),
            'total_stok': int(r['total_stok']),
            'total_nilai': int(r['total_nilai']),
        }
        for r in cat_rows
    }
    cat_breakdown = [cat_row_map[cat] for cat in CATEGORIES if cat in cat_row_map]
    for cat, data in cat_row_map.items():
        if cat not in CATEGORIES:
            cat_breakdown.append(data)

    top_items = fetch_all(
        f"SELECT {ITEM_COLUMNS} FROM items ORDER BY (stok * harga) DESC, id ASC LIMIT 5"
    )
    low_stock = fetch_all(
        f"SELECT {ITEM_COLUMNS} FROM items WHERE stok <= stok_min ORDER BY id ASC"
    )

    return render_template('laporan.html',
                           kpi=kpi,
                           kategori_data=json.dumps(kategori_data),
                           cat_breakdown=cat_breakdown,
                           top_items=top_items,
                           low_stock=low_stock,
                           page_title='Laporan Inventaris')


@app.route('/profil', methods=['GET', 'POST'])
@login_required
def profil():
    user = get_session_user()

    if request.method == 'POST':
        profile_data = {
            'nama': request.form.get('nama', '').strip(),
            'email': request.form.get('email', '').strip(),
            'telepon': request.form.get('telepon', '').strip(),
            'jabatan': request.form.get('jabatan', '').strip(),
            'perusahaan': request.form.get('perusahaan', '').strip(),
            'alamat': request.form.get('alamat', '').strip(),
        }
        errors = []

        if not profile_data['nama']:
            errors.append('Nama lengkap wajib diisi.')
        elif len(profile_data['nama']) > 100:
            errors.append('Nama lengkap maksimal 100 karakter.')

        email = profile_data['email']
        if not email or not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', email):
            errors.append('Masukkan alamat email yang valid.')
        elif len(email) > 120:
            errors.append('Email maksimal 120 karakter.')

        if len(profile_data['telepon']) > 30:
            errors.append('Nomor telepon maksimal 30 karakter.')
        if len(profile_data['jabatan']) > 100:
            errors.append('Jabatan maksimal 100 karakter.')
        if len(profile_data['perusahaan']) > 150:
            errors.append('Nama perusahaan maksimal 150 karakter.')

        if not errors:
            email_owner = fetch_one(
                "SELECT id FROM users WHERE LOWER(email) = LOWER(%s) AND id <> %s LIMIT 1",
                (email, user['id']),
            )
            if email_owner:
                errors.append('Email tersebut sudah digunakan akun lain.')

        avatar_initial = ''.join(part[0] for part in profile_data['nama'].split()[:2]).upper()
        if errors:
            display_user = dict(user)
            display_user.update(profile_data)
            display_user['avatar_initial'] = avatar_initial
            for error in errors:
                flash(error, 'danger')
            return render_template('profil.html',
                                   user=display_user,
                                   edit_mode=True,
                                   page_title='Profil')

        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE users
                    SET nama = %s, email = %s, telepon = %s, jabatan = %s,
                        perusahaan = %s, alamat = %s, avatar_initial = %s
                    WHERE id = %s
                    """,
                    (
                        profile_data['nama'],
                        email,
                        profile_data['telepon'],
                        profile_data['jabatan'],
                        profile_data['perusahaan'],
                        profile_data['alamat'],
                        avatar_initial,
                        user['id'],
                    ),
                )

        session['nama'] = profile_data['nama']
        session['inisial'] = avatar_initial
        flash('Profil berhasil diperbarui.', 'success')
        return redirect(url_for('profil'))

    return render_template('profil.html',
                           user=user,
                           edit_mode=request.args.get('edit') == '1',
                           page_title='Profil')


@app.route('/bantuan')
@login_required
def bantuan():
    return render_template('bantuan.html',
                           faq_list=FAQ_LIST,
                           page_title='Bantuan')


# ───────────────────────────────────────────
# API ENDPOINTS (JWT PROTECTED)
# ───────────────────────────────────────────


@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json(silent=True)
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'error': 'Username dan password wajib diisi'}), 400

    user = find_user(data.get('username'))
    if not user or not check_password_hash(user['password_hash'], data.get('password')):
        return jsonify({'error': 'Username atau password salah'}), 401

    now = datetime.now(timezone.utc)
    exp = now + timedelta(hours=1)
    payload = {
        'sub': user['username'],
        'username': user['username'],
        'nama': user['nama'],
        'role': user['role'],
        'iat': now,
        'exp': exp,
    }
    token = jwt.encode(payload, JWT_SECRET_KEY, algorithm='HS256')
    return jsonify({
        'message': 'Login berhasil',
        'access_token': token,
        'token_type': 'Bearer',
        'expires_in': 3600,
        'role': user['role'],
        'user': {
            'username': user['username'],
            'nama': user['nama'],
            'role': user['role'],
            'jabatan': user['jabatan'],
        },
    }), 200


@app.route('/api/barang', methods=['GET'])
@jwt_required
def api_barang_list():
    barang_list = fetch_all(f"SELECT {ITEM_COLUMNS} FROM items ORDER BY id ASC")
    return jsonify({
        'status': 'success',
        'total': len(barang_list),
        'requested_by': g.jwt_user.get('username'),
        'data': barang_list,
    }), 200


@app.route('/api/barang/<int:barang_id>', methods=['GET'])
@jwt_required
def api_barang_detail(barang_id):
    barang = fetch_one(f"SELECT {ITEM_COLUMNS} FROM items WHERE id = %s", (barang_id,))
    if barang:
        return jsonify(barang), 200
    return jsonify({'error': 'Not found'}), 404


if __name__ == '__main__':
    app.run(debug=True, port=5000)
