import sqlite3
conn = sqlite3.connect("waschkueche.db")
cursor = conn.cursor()

def init_db():
    
    cursor.execute("""   CREATE TABLE IF NOT EXISTS machine (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        Status  TEXT )""") 

    cursor.execute("SELECT COUNT(*) FROM machine")
    anzahl = cursor.fetchone()[0]

    if anzahl == 0:
            cursor.execute(
                "INSERT INTO machine (name, status) VALUES (?, ?)",
                 ("Waschmaschine 1", "frei")
                   )
    conn.commit()    

def getstatus():
    zeile = conn.execute("SELECT status FROM machine WHERE id = 1",).fetchone()[0]
    return zeile

def set_status(neuer_status):
   cursor.execute("UPDATE machine SET status = ? WHERE id = 1", (neuer_status,)) 
   conn.commit()


init_db()
print(getstatus())
set_status("belegt")
print(getstatus())