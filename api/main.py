# api/main.py
from fastapi import FastAPI
from pydantic import BaseModel
from src.rag_chain import get_response

app = FastAPI(
    title="Scholarship RAG API",
    version="1.0.0")


class QueryRequest(BaseModel):
    question: str


@app.get("/")
def home():

    return {
        "message": "Scholarship RAG API Running Successfully"}


@app.post("/ask")
def ask_question(request: QueryRequest):

    answer = get_response(
        request.question)

    return {
        "question": request.question,
        "answer": answer}