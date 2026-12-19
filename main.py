import sqlite3
from db import init_db,getstatus, set_status

from fastapi import FastAPI

app= FastAPI()
init_db()




@app.get("/") 
def auskunft():
   
    
    return {"status": getstatus()}


      
        

@app.post("/belegen")
def belegen():
    set_status("belegt")
    return auskunft()
    
    


@app.post("/freigeben")
def freigeben():
     set_status("frei")
     return auskunft()