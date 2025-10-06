from fastapi import FastAPI, Depends
from pydantic import BaseModel
from contextlib import asynccontextmanager
from llama_cpp import Llama

from llm import init_model
from api_models import (
    QuestionRequest,
    QuestionResponse,
    HealthCheck,
    ChatRequest,
)

from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.llm = init_model()
    yield
    
app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_llm():
    return app.state.llm

@app.get("/")
def read_root():
    return HealthCheck(healthy=True)

@app.post("/question")
def get_answer(data: QuestionRequest, llm: Llama = Depends(get_llm)):
    answer = llm(
        f"Q: {data.q} A:",  
        max_tokens=32,  
        stop=[
            "Q:",
            "\n",
        ],
    )
    return QuestionResponse(answer=answer["choices"][0]["text"])

@app.post("/chat")
def chat(data: ChatRequest, llm: Llama = Depends(get_llm)):
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant that answers questions.",
        },
        *[
            {"role": message.role, "content": message.content}
            for message in data.messages
        ],
    ]
    answer = llm.create_chat_completion(
        messages=messages,
    )
    return QuestionResponse(answer=answer["choices"][0]["message"]["content"])