from fastapi import FastAPI
from recon.utils import read_json

app = FastAPI()

@app.get("/")
def root():
    return {"status": "IASDM running"}

@app.get("/report")
def report():
    return read_json("data/reports/report.json")