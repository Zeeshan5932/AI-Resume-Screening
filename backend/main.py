from fastapi import FastAPI
from api import resume, interview

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

app = FastAPI(title="AI Resume interview system")

app.include_router(resume.router)
app.include_router(interview.router)

@app.get("/")
def root():
    return {"status" : "API is running"}