from db import init_db,getstatus, set_status
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse


templates = Jinja2Templates(directory="templates")

app= FastAPI()
init_db()




@app.get("/") 
def startseite(request: Request):
    return templates.TemplateResponse(request, "index.html", {"status": getstatus()})




      
        

@app.post("/belegen")
def belegen():
    set_status("belegt")
    
    return RedirectResponse("/", status_code=303)
    
    


@app.post("/freigeben")
def freigeben():
     set_status("frei")
     return  RedirectResponse("/", status_code=303)