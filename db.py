import sqlite3
import os


DB_PATH = os.environ.get("DB_PATH", "waschkueche.db")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""CREATE TABLE IF NOT EXISTS machine (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        status TEXT
    )""")

    anzahl = conn.execute("SELECT COUNT(*) FROM machine").fetchone()[0]

    if anzahl == 0:
        conn.execute(
            "INSERT INTO machine (name, status) VALUES (?, ?)",
            ("Waschmaschine 1", "frei")
        )

    conn.commit()
    conn.close()


def getstatus():
    conn = sqlite3.connect(DB_PATH)
    status = conn.execute("SELECT status FROM machine WHERE id = 1").fetchone()[0]
    conn.close()
    return status


def set_status(neuer_status):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("UPDATE machine SET status = ? WHERE id = 1", (neuer_status,))
    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print(getstatus())
    set_status("belegt")
    print(getstatus())