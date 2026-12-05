
import logging
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

from retriever import load_vector_store
from recon_agent import ask_recon
from database import init_db, save_interaction, get_history


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


index = None
chunks = None


# Initialize database and load vector store at startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    global index, chunks

    logger.info("Initializing Recon database...")
    init_db()

    logger.info("Loading Northwind vector store...")
    index, chunks = load_vector_store()

    logger.info("Recon API is ready!")

    yield

    logger.info("Recon API shutting down...")


app = FastAPI(
    title="Recon API",
    description="Northwind company policy assistant",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Recon API is running!"
    }


# Submit a question to Recon and save the result
@app.post("/ask")
def ask_question(request: QuestionRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        result = ask_recon(
            request.question,
            index,
            chunks
        )

        save_interaction(
            request.question,
            result
        )

        return result

    except Exception:
        logger.exception("Error while processing Recon question")

        raise HTTPException(
            status_code=500,
            detail="Recon could not process or save the result."
        )


# Retrieve previous interactions
@app.get("/history")
def history(limit: int = Query(default=50, ge=1, le=100)):

    try:
        return get_history(limit)

    except Exception:
        logger.exception("Error while retrieving interaction history")

        raise HTTPException(
            status_code=500,
            detail="Could not retrieve interaction history."
        )
