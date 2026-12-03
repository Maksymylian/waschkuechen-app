from fastapi import FastAPI

app = FastAPI()
status = "frei"

@app.get("/") 
def auskunft():
    return {"status": status}

@app.post("/belegen")
def belegen():
    global status
    status = "belegt"
    return  {"status": status}


@app.post("/freigeben")
def freigeben():
    global status
    status = "frei"
    return{"status": status}

    