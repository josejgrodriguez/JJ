# init_db.py
import os
import sqlite3

os.makedirs("data/database", exist_ok=True)
conn = sqlite3.connect("data/database/operations.db")
cursor = conn.cursor()

# 1. Create Tables (from Page 17)
cursor.executescript("""
DROP TABLE IF EXISTS shipments;
DROP TABLE IF EXISTS incidents;
DROP TABLE IF EXISTS audit_log;

CREATE TABLE shipments (
    shipment_id TEXT PRIMARY KEY,
    dispatch_time TEXT NOT NULL,
    estimated_delivery TEXT,
    actual_delivery TEXT,
    destination TEXT NOT NULL,
    priority TEXT NOT NULL,
    status TEXT NOT NULL,
    carrier TEXT NOT NULL
);

CREATE TABLE incidents (
    incident_id TEXT PRIMARY KEY,
    shipment_id TEXT NOT NULL,
    incident_type TEXT NOT NULL,
    description TEXT,
    status TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    action TEXT NOT NULL,
    actor TEXT NOT NULL,
    timestamp TEXT NOT NULL,
    details TEXT
);
""")

# 2. Seed Fixed Test Records (from Page 16 & Page 22)
shipments = [
    ("SHP-10025", "2026-12-10T08:00:00-03:00", "2026-12-12T16:00:00-03:00", None, "Santiago", "CRITICAL", "IN_TRANSIT", "FakeExpress"),
    ("SHP-10026", "2026-12-11T06:00:00-03:00", "2026-12-12T04:00:00-03:00", None, "Valparaiso", "NORMAL", "IN_TRANSIT", "FakeExpress"),
    ("SHP-10027", "2026-12-09T09:00:00-03:00", "2026-12-11T10:00:00-03:00", "2026-12-11T09:45:00-03:00", "Concepcion", "HIGH", "DELIVERED", "FakeExpress"),
    ("SHP-10028", "2026-12-10T12:00:00-03:00", None, None, "Antofagasta", "NORMAL", "DELAYED", "FakeExpress"),
]

cursor.executemany("""
INSERT INTO shipments VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", shipments)

conn.commit()
conn.close()
print("Database initialized and seeded at data/database/operations.db")
