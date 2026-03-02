import os, uuid, json, asyncio
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from worker import process_job

app = FastAPI()
templates = Jinja2Templates(directory="templates")

BASE="jobs"
os.makedirs(BASE,exist_ok=True)

@app.get("/",response_class=HTMLResponse)
def home(request:Request):
    return templates.TemplateResponse("index.html",{"request":request})

@app.post("/upload")
async def upload(file:UploadFile=File(...)):
    job=str(uuid.uuid4())
    path=f"{BASE}/{job}"
    os.makedirs(path)

    csv_path=f"{path}/input.csv"
    with open(csv_path,"wb") as f:
        f.write(await file.read())

    open(f"{path}/status.json","w").write('{"done":0,"total":1}')

    asyncio.create_task(process_job(job,csv_path))

    return {"job_id":job}

@app.get("/status/{job}")
def status(job:str):
    return json.load(open(f"{BASE}/{job}/status.json"))

@app.get("/download/{job}")
def download(job:str):
    return FileResponse(f"{BASE}/{job}/output.csv",filename="engagement.csv")