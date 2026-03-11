import sqlite3

def get_connection():
    conn = sqlite3.connect("salon.db", check_same_thread=False)
    conn.execute("PRAGMA foreign_keys = ON")  # 🔥 Enable foreign keys
    return conn

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Leads table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS leads (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        service_interest TEXT,
        status TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Bookings table with FOREIGN KEY CASCADE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        lead_id INTEGER,
        service TEXT,
        date TEXT,
        staff TEXT,
        price REAL,
        status TEXT,
        FOREIGN KEY (lead_id) REFERENCES leads(id) ON DELETE CASCADE
    )
    """)

    # Inventory table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS inventory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_name TEXT,
        quantity INTEGER
    )
    """)

    conn.commit()
    conn.close()
