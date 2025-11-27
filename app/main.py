# bot answering from existing .txt file
from fastapi import FastAPI
from pydantic import BaseModel
from app.doc_qa import run_doc_qa    #Like chatbot before

app = FastAPI()

class QARequest(BaseModel):
    question: str                    #Similar to "message" before

@app.post("/doc-qa")
def doc_qa(request: QARequest):
    answer = run_doc_qa(request.question)
    return {"answer": answer}
