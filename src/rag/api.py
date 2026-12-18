"""Local HTTP interface for the Next.js comparison viewer."""

import argparse
from contextlib import asynccontextmanager, closing

import openai
import uvicorn
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field, field_validator

from rag.cases import CASES, MINERVA_CASES, TEXTBOOK_CASES
from rag.pipeline import Pipeline


@asynccontextmanager
async def lifespan(app: FastAPI):
    with closing(Pipeline()) as pipeline:
        pipeline.use_memory_snapshot()
        app.state.pipeline = pipeline
        yield


app = FastAPI(title="RAG Explorer", lifespan=lifespan)


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=2000)

    @field_validator("question", mode="before")
    @classmethod
    def strip_question(cls, value):
        return value.strip() if isinstance(value, str) else value


@app.get("/examples")
def examples():
    return {
        "questions": [case.question for case in CASES],
        "groups": [
            {
                "title": "Theory of Computation",
                "questions": [case.question for case in TEXTBOOK_CASES],
            },
            {
                "title": "Minerva HC Guide",
                "questions": [case.question for case in MINERVA_CASES],
            },
        ],
    }


@app.post("/ask")
def ask(body: Question, request: Request):
    try:
        return request.app.state.pipeline.ask(body.question)
    except openai.RateLimitError as exc:
        raise HTTPException(
            429, "Model rate limit reached. Try again later."
        ) from exc
    except openai.APITimeoutError as exc:
        raise HTTPException(504, "Generation timed out. Try again.") from exc
    except openai.AuthenticationError as exc:
        raise HTTPException(
            502, "Check the API key on the Python server."
        ) from exc
    except (openai.APIError, ValueError) as exc:
        raise HTTPException(502, "Model request failed. Try again.") from exc


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--port", type=int, default=8000, help="Local port (default: 8000)."
    )
    args = parser.parse_args()
    uvicorn.run(app, host="127.0.0.1", port=args.port)
