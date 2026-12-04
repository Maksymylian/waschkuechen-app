import sqlite3

from fastapi import FastAPI
DB_PFAD = "waschkueche.db"
app= FastAPI()

def datenbank_einrichten():
    con = sqlite3.connect(DB_PFAD)
    con.execute(
         "CREATE TABLE IF NOT EXISTS maschine ("
        "id INTEGER PRIMARY KEY, "
        "status TEXT NOT NULL)"
    )

    con.execute("INSERT OR IGNORE INTO maschine(id,status) VALUES  (1, 'frei')")
    con.commit()
    con.close()
    
datenbank_einrichten()

@app.get("/") 
def auskunft():
    con = sqlite3.connect(DB_PFAD)
    wertGrob = con.execute( "SELECT status FROM maschine WHERE id = 1" )
    wertTupel= wertGrob.fetchone()
    wert = wertTupel[0]
    con.close()
    return {"status": wert}


def status_setzen(neuer_status):
      con = sqlite3.connect(DB_PFAD)
      con.execute("UPDATE maschine SET status = ? Where id=1",
       (neuer_status,),)
      con.commit()
      con.close()
      
      

        

@app.post("/belegen")
def belegen():
    status_setzen("belegt")
    return auskunft()
    
    


@app.post("/freigeben")
def freigeben():
     status_setzen("frei")
     return auskunft()