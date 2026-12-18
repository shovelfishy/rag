# RAG Explorer

RAG Explorer compares GPT answers with and without passages retrieved from [Theory of Computation](src/documents/theory%20of%20computation.md) and the [Minerva HC Guide](src/documents/minerva-hc-guide.md).

## Setup

Use Python 3.12, uv, Node.js 22 and npm. Run all commands from the repository root.

`uv sync` creates `.venv` and installs Python dependencies. Activation is optional with `uv run`.

```sh
uv sync --locked
source .venv/bin/activate
npm --prefix web ci
```

Set `OPENAI_API_KEY=your_key_here` in the root `.env` file. The first run embeds both documents and saves a local Qdrant index in `qdrant_db/`. Embeddings, answers and evaluations use your OpenAI account.

## Web app

Start the FastAPI backend on port 8000.

```sh
uv run api
```

In a second terminal, start Next.js and open [RAG Explorer](http://127.0.0.1:3217).

```sh
npm --prefix web run dev -- --port 3217
```

## Terminal

Chat and evaluation work without either server. Use `--verbose` to see retrieved passages and similarity scores. Type `quit` to exit.

```sh
uv run rag
uv run rag --verbose
```

### Evaluate answers

The default run grades all 40 questions and saves a JSON report in `results/`. Use `--dataset` and `--cases` to select questions by number, starting at 1 in each [question set](src/rag/cases.py). Retrieval still searches both documents.

```sh
uv run evaluate
uv run evaluate --dataset minerva --cases 3
uv run evaluate --dataset textbook --cases 1 5 8 --strategy top5
uv run evaluate --dataset textbook --cases 1 5 8 --strategy window
uv run evaluate --dataset textbook --cases '{"textbook": [3, 12], "textbook": [5, 9, 17]}' --strategy window
uv run evaluate --help
```

## Retrieval and models

- **`top5`** retrieves the five most similar passages across both documents.
- **`window`** (default) starts with those five, adds adjacent passages for each textbook match and follows the **Related HCs** links from the highest-ranked HC entry.

Set `DEFAULT_STRATEGY` to `"top5"` or `"window"` in [pipeline.py](src/rag/pipeline.py) and restart any running backend or chat. The evaluator’s `--strategy` flag overrides this setting for one run.

The same file sets `ANSWER_MODEL` to `gpt-5.6` and `EMBEDDING_MODEL` to `text-embedding-3-small`.
