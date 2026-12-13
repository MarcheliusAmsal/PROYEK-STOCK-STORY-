"""
Database initialization and idempotent auto-seeding script for StockStory.
Creates the MySQL database (when permitted), tables, and seeds initial dummy data.
"""
import os
import random
from datetime import datetime, timedelta

import sqlite3
from werkzeug.security import generate_password_hash

from db import DB_ENGINE, SQLITE_PATH, BASE_DIR, get_connection

SEED_USERS = [
    {
        'username': 'admin',
        'password_plain': 'admin123',
        'role': 'admin',
        'jabatan': 'Admin Gudang',
        'nama': 'Ahmad Rizky',
        'email': 'ahmad.rizky@stockstory.id',
        'perusahaan': 'PT. StockStory Indonesia',
        'telepon': '+62 812 3456 7890',
        'alamat': 'Jl. Merdeka No. 123, Jakarta Pusat',
        'bergabung': '15 Januari 2025',
        'avatar_initial': 'AR',
    },
    {
        'username': 'petugas',
        'password_plain': 'petugas123',
        'role': 'petugas',
        'jabatan': 'Staf Petugas Gudang',
        'nama': 'Budi Santoso',
        'email': 'budi.petugas@stockstory.id',
        'perusahaan': 'PT. StockStory Indonesia',
        'telepon': '+62 813 9876 5432',
        'alamat': 'Jl. Sudirman No. 45, Jakarta Selatan',
        'bergabung': '10 Maret 2025',
        'avatar_initial': 'BS',
    },
]

SEED_ITEMS = [
    {'id': 1, 'kode': 'BRG-001', 'nama': 'Laptop ASUS VivoBook', 'kategori': 'Elektronik', 'stok': 25, 'satuan': 'Unit', 'harga': 8500000, 'lokasi': 'Gudang A', 'stok_min': 5, 'gambar': '', 'deskripsi': 'Laptop ASUS VivoBook 14 inch, RAM 8GB, SSD 512GB'},
    {'id': 2, 'kode': 'BRG-002', 'nama': 'Mouse Wireless Logitech', 'kategori': 'Elektronik', 'stok': 150, 'satuan': 'Unit', 'harga': 250000, 'lokasi': 'Gudang A', 'stok_min': 20, 'gambar': '', 'deskripsi': 'Mouse wireless Logitech M331 Silent'},
    {'id': 3, 'kode': 'BRG-003', 'nama': 'Kertas HVS A4 80gsm', 'kategori': 'Alat Tulis', 'stok': 500, 'satuan': 'Rim', 'harga': 55000, 'lokasi': 'Gudang B', 'stok_min': 50, 'gambar': '', 'deskripsi': 'Kertas HVS A4 80 gram, 500 lembar per rim'},
    {'id': 4, 'kode': 'BRG-004', 'nama': 'Tinta Printer Canon', 'kategori': 'Alat Tulis', 'stok': 80, 'satuan': 'Botol', 'harga': 95000, 'lokasi': 'Gudang B', 'stok_min': 10, 'gambar': '', 'deskripsi': 'Tinta printer Canon GI-790 Black'},
    {'id': 5, 'kode': 'BRG-005', 'nama': 'Mie Instan Goreng', 'kategori': 'Makanan', 'stok': 1200, 'satuan': 'Pcs', 'harga': 3500, 'lokasi': 'Gudang C', 'stok_min': 100, 'gambar': '', 'deskripsi': 'Mie instan goreng rasa original'},
    {'id': 6, 'kode': 'BRG-006', 'nama': 'Air Mineral 600ml', 'kategori': 'Minuman', 'stok': 2400, 'satuan': 'Botol', 'harga': 4000, 'lokasi': 'Gudang C', 'stok_min': 200, 'gambar': '', 'deskripsi': 'Air mineral kemasan botol 600ml'},
    {'id': 7, 'kode': 'BRG-007', 'nama': 'Kaos Polos Hitam', 'kategori': 'Pakaian', 'stok': 300, 'satuan': 'Pcs', 'harga': 75000, 'lokasi': 'Gudang D', 'stok_min': 30, 'gambar': '', 'deskripsi': 'Kaos polos cotton combed 30s warna hitam'},
    {'id': 8, 'kode': 'BRG-008', 'nama': 'Keyboard Mechanical', 'kategori': 'Elektronik', 'stok': 45, 'satuan': 'Unit', 'harga': 450000, 'lokasi': 'Gudang A', 'stok_min': 10, 'gambar': '', 'deskripsi': 'Keyboard mechanical RGB blue switch'},
    {'id': 9, 'kode': 'BRG-009', 'nama': 'Sapu Lantai', 'kategori': 'Peralatan', 'stok': 60, 'satuan': 'Pcs', 'harga': 35000, 'lokasi': 'Gudang E', 'stok_min': 10, 'gambar': '', 'deskripsi': 'Sapu lantai ijuk gagang kayu'},
    {'id': 10, 'kode': 'BRG-010', 'nama': 'Pulpen Pilot G2', 'kategori': 'Alat Tulis', 'stok': 3, 'satuan': 'Lusin', 'harga': 180000, 'lokasi': 'Gudang B', 'stok_min': 5, 'gambar': '', 'deskripsi': 'Pulpen gel Pilot G2 0.5mm hitam'},
]


def ensure_database():
    """Connect directly to DB_NAME; create database first if missing (with try-except for shared hosts)."""
    if DB_ENGINE == 'sqlite':
        return get_connection()
    import pymysql
    db_name = os.getenv('DB_NAME', 'stockstory_db').strip()
    try:
        conn = get_connection(include_db=True)
        print(f"[OK] Terhubung langsung ke database '{db_name}'.")
        return conn
    except pymysql.err.OperationalError as exc:
        # Error 1049 = Unknown database
        if exc.args and exc.args[0] != 1049:
            raise
        print(f"[INFO] Database '{db_name}' belum ditemukan. Mencoba membuat database...")

    safe_db_name = db_name.replace('`', '``')
    with get_connection(include_db=False) as server_conn:
        with server_conn.cursor() as cursor:
            try:
                cursor.execute(
                    f"CREATE DATABASE IF NOT EXISTS `{safe_db_name}` "
                    "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
                )
                print(f"[OK] Database '{db_name}' berhasil dibuat / dipastikan tersedia.")
            except Exception as create_err:
                print(f"[WARN] Perintah CREATE DATABASE dilewati/ditolak server: {create_err}")

    conn = get_connection(include_db=True)
    print(f"[OK] Terhubung ke database '{db_name}'.")
    return conn


def create_tables(conn):
    """Create relational tables if they do not exist."""
    with conn.cursor() as cursor:
        statements = [
            """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) NOT NULL UNIQUE,
                password_hash VARCHAR(255) NOT NULL,
                role VARCHAR(50) NOT NULL DEFAULT 'petugas',
                jabatan VARCHAR(100) NOT NULL DEFAULT '',
                nama VARCHAR(100) NOT NULL,
                email VARCHAR(120) NOT NULL UNIQUE,
                perusahaan VARCHAR(150) NOT NULL DEFAULT '',
                telepon VARCHAR(30) NOT NULL DEFAULT '',
                alamat TEXT,
                bergabung VARCHAR(50) NOT NULL DEFAULT '',
                avatar_initial VARCHAR(10) NOT NULL DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """,

            """
            CREATE TABLE IF NOT EXISTS items (
                id INT AUTO_INCREMENT PRIMARY KEY,
                kode VARCHAR(30) NOT NULL UNIQUE,
                nama VARCHAR(150) NOT NULL,
                kategori VARCHAR(80) NOT NULL,
                stok INT NOT NULL DEFAULT 0,
                satuan VARCHAR(30) NOT NULL,
                harga BIGINT NOT NULL DEFAULT 0,
                lokasi VARCHAR(100) NOT NULL DEFAULT '',
                stok_min INT NOT NULL DEFAULT 0,
                gambar VARCHAR(255) NOT NULL DEFAULT '',
                deskripsi TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """,

            """
            CREATE TABLE IF NOT EXISTS transactions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                kode_transaksi VARCHAR(30) NOT NULL UNIQUE,
                tipe ENUM('masuk', 'keluar') NOT NULL,
                item_id INT NULL,
                user_id INT NULL,
                barang_nama VARCHAR(150) NOT NULL,
                barang_kode VARCHAR(30) NOT NULL,
                kategori VARCHAR(80) NOT NULL,
                jumlah INT NOT NULL,
                satuan VARCHAR(30) NOT NULL,
                tanggal DATE NOT NULL,
                keterangan TEXT,
                petugas VARCHAR(100) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                CONSTRAINT fk_transactions_item
                    FOREIGN KEY (item_id) REFERENCES items(id)
                    ON DELETE SET NULL ON UPDATE CASCADE,
                CONSTRAINT fk_transactions_user
                    FOREIGN KEY (user_id) REFERENCES users(id)
                    ON DELETE SET NULL ON UPDATE CASCADE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """
        ]
        for sql in statements:
            if DB_ENGINE == 'sqlite':
                sql = (sql.replace('INT AUTO_INCREMENT PRIMARY KEY', 'INTEGER PRIMARY KEY AUTOINCREMENT')
                       .replace('VARCHAR(50)', 'TEXT').replace('VARCHAR(255)', 'TEXT')
                       .replace('VARCHAR(100)', 'TEXT').replace('VARCHAR(120)', 'TEXT')
                       .replace('VARCHAR(150)', 'TEXT').replace('VARCHAR(30)', 'TEXT')
                       .replace('VARCHAR(80)', 'TEXT').replace('BIGINT', 'INTEGER')
                       .replace("ENUM('masuk', 'keluar')", 'TEXT')
                       .replace(' ON UPDATE CURRENT_TIMESTAMP', '')
                       .replace(') ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci', ')'))
            cursor.execute(sql)
    print("[OK] Tabel 'users', 'items', dan 'transactions' siap.")


def seed_users(conn):
    """Idempotently seed default admin and petugas users."""
    inserted = 0
    with conn.cursor() as cursor:
        for u in SEED_USERS:
            cursor.execute("SELECT id FROM users WHERE username = %s", (u['username'],))
            if cursor.fetchone() is None:
                cursor.execute(
                    """
                    INSERT INTO users (
                        username, password_hash, role, jabatan, nama, email,
                        perusahaan, telepon, alamat, bergabung, avatar_initial
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        u['username'],
                        generate_password_hash(u['password_plain']),
                        u['role'],
                        u['jabatan'],
                        u['nama'],
                        u['email'],
                        u['perusahaan'],
                        u['telepon'],
                        u['alamat'],
                        u['bergabung'],
                        u['avatar_initial'],
                    ),
                )
                inserted += 1
    print(f"[OK] Seeding users selesai ({inserted} user baru ditambahkan).")


def seed_items(conn):
    """Idempotently seed initial inventory items."""
    inserted = 0
    with conn.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) AS total FROM items")
        if cursor.fetchone()['total'] == 0:
            for item in SEED_ITEMS:
                cursor.execute(
                    """
                    INSERT IGNORE INTO items (
                        id, kode, nama, kategori, stok, satuan, harga,
                        lokasi, stok_min, gambar, deskripsi
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        item['id'],
                        item['kode'],
                        item['nama'],
                        item['kategori'],
                        item['stok'],
                        item['satuan'],
                        item['harga'],
                        item['lokasi'],
                        item['stok_min'],
                        item['gambar'],
                        item['deskripsi'],
                    ),
                )
                inserted += cursor.rowcount
    print(f"[OK] Seeding items selesai ({inserted} barang baru ditambahkan).")


def seed_transactions(conn):
    """Idempotently seed 50 dummy transaction records."""
    inserted = 0
    with conn.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) AS total FROM transactions")
        if cursor.fetchone()['total'] == 0:
            cursor.execute("SELECT id, kode, nama, kategori, satuan FROM items ORDER BY id ASC")
            items = cursor.fetchall()
            if not items:
                print("[WARN] Tabel items kosong, seeding transactions dilewati.")
                return

            cursor.execute("SELECT id, nama FROM users")
            user_map = {u['nama']: u['id'] for u in cursor.fetchall()}

            rng = random.Random(42)
            types = ['masuk', 'keluar']
            petugas_names = ['Ahmad Rizky', 'Siti Nurhaliza', 'Budi Santoso', 'Dewi Lestari']
            today = datetime.now()

            for i in range(1, 51):
                tipe = rng.choice(types)
                brg = rng.choice(items)
                qty = rng.randint(1, 50)
                days_ago = rng.randint(0, 60)
                tanggal = (today - timedelta(days=days_ago)).strftime('%Y-%m-%d')
                petugas_name = rng.choice(petugas_names)
                keterangan = (
                    f"{'Penerimaan' if tipe == 'masuk' else 'Pengeluaran'} barang "
                    f"dari {'supplier' if tipe == 'masuk' else 'departemen'}"
                )

                cursor.execute(
                    """
                    INSERT IGNORE INTO transactions (
                        id, kode_transaksi, tipe, item_id, user_id,
                        barang_nama, barang_kode, kategori, jumlah, satuan,
                        tanggal, keterangan, petugas
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        i,
                        f"TRX-{str(i).zfill(4)}",
                        tipe,
                        brg['id'],
                        user_map.get(petugas_name),
                        brg['nama'],
                        brg['kode'],
                        brg['kategori'],
                        qty,
                        brg['satuan'],
                        tanggal,
                        keterangan,
                        petugas_name,
                    ),
                )
                inserted += cursor.rowcount
    print(f"[OK] Seeding transactions selesai ({inserted} transaksi baru ditambahkan).")


def init_database():
    """Run full database initialization and seeding."""
    with ensure_database() as conn:
        create_tables(conn)
        seed_users(conn)
        seed_items(conn)
        seed_transactions(conn)


if __name__ == '__main__':
    init_database()
