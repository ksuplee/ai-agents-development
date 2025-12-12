from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI()
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

class SumReq(BaseModel):
    text: str

@app.get("/")
def root():
    return {"message": "HF Model API running"}

@app.post("/summarize")
def summarize(req: SumReq):
    summary = summarizer(req.text, max_length=80, min_length=20, do_sample=False)
    return {"summary": summary[0]["summary_text"]}
