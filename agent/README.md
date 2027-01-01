# FinVault Agent

The agent provides a FastAPI service for ingesting financial-report PDFs and
answering questions using retrieval-augmented generation (RAG). It stores
document chunks in Qdrant and retrieves them with a hybrid of dense semantic
search and sparse BM25 search.

This is the document-ingestion and question-answering service; user
registration and login are handled by the separate
[backend service](../backend/README.md). See the
[repository README](../README.md) for the overall project layout and local
service startup.

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- A reachable Qdrant instance
- API credentials for the selected embedding provider and the Groq chat model

## Configuration

Run the service from the `agent` directory. Put configuration in an `agent/.env`
file or provide it in the process environment:

| Variable | Purpose |
| --- | --- |
| `QDRANT_DB_URL` | URL for the Qdrant instance |
| `QDRANT_DB_COLLECTION_NAME` | Collection used for document chunks |
| `GROQ_API_KEY` | Credential used by the Groq chat model for metadata extraction and answers |
| `APP_ENV` | Set to `prod` to use Cohere; any other value (including unset) uses Voyage |
| `VOYAGE_API_KEY` | Credential used by Voyage embeddings in the default development configuration |
| `COHERE_API_KEY` | Credential used by Cohere embeddings when `APP_ENV=prod` |
| `HF_TOKEN` | Optional Hugging Face credential, if needed by the local environment or dependencies |

Embedding settings are selected in `app/core/config.py`:

| Environment | Provider | Model | Dense vector size | Sparse model |
| --- | --- | --- | ---: | --- |
| Development (default) | Voyage | `voyage-4` | 1024 | `Qdrant/bm25` |
| Production (`APP_ENV=prod`) | Cohere | `embed-v4.0` | 1536 | `Qdrant/bm25` |

The configured Qdrant URL and collection name are required when the vector
store is initialized. Keep credentials in environment variables; do not commit
the `.env` file.

## Install and run

From the `agent` directory:

```powershell
uv sync
uv run uvicorn app.main:app --reload
```

```cmd
fastapi dev app/main.py (To run in development mode)
fastapi run app/main.py
```

The API is served at `http://127.0.0.1:8000`. Interactive API documentation is
available at `/docs`; `GET /health` returns `{"status":"OK"}` when the service
is running.

## API

### Ingest PDFs

`POST /embeddings/upload` accepts paths to files that are readable by the
server process:

```json
{
  "files": [
    "C:\\data\\annual-report.pdf"
  ]
}
```

The response reports valid and invalid paths, and valid files are processed as
background tasks. The endpoint accepts server-side paths; it does not upload
file contents. PDF parsing uses Docling.

For each file, ingestion:

1. Parses the PDF into documents.
2. Extracts company, document type, fiscal year, and fiscal quarter metadata
   from the first five parsed documents using the Groq structured-output model.
3. Splits documents into chunks of 1,000 characters with 250 characters of
   overlap.
4. Generates a dense embedding for each chunk.
5. Upserts each chunk to Qdrant with the dense vector, a BM25 sparse document,
   the extracted metadata, source document metadata, and the chunk text in
   `original_text`.

`POST /embeddings/all` is currently a stub and does not perform ingestion.

### Ask a question

`POST /query` accepts:

```json
{
  "query": "What is the impact of ASC 825 for Amazon?"
}
```

The service extracts filter metadata from the question, embeds the question,
and performs hybrid search. Retrieved chunk text is passed to the answer model
with instructions to use only the retrieved context; if it is insufficient,
the model is instructed to answer `"I don't know"`. The response is returned
as:

```json
{
  "response": "..."
}
```

## Qdrant collection and retrieval

When the configured collection does not exist, the vector store creates it
with:

- A named `dense` vector using cosine distance and the selected provider's
  configured dimension.
- A named `sparse` vector with Qdrant's IDF modifier. Sparse vectors are
  generated from chunk text using the `Qdrant/bm25` model.
- A lowercase, word-tokenized text index on the `company` payload field.

Each stored point also includes `company`, `doc_type`, `fiscal_year`,
`fiscal_quarter`, any source metadata from the parsed document, and
`original_text`.

Question retrieval uses two filtered prefetches: the dense vector search and
the sparse BM25 search each retrieve up to 20 candidates. Qdrant fuses those
candidate lists with reciprocal rank fusion (RRF), returning up to five
results with payloads. The company filter uses text matching; optional document
type, fiscal year, and fiscal quarter filters use exact value matching.

**Existing collection compatibility:** collection creation only runs when the
collection is absent; the application does not migrate an existing collection.
The hybrid implementation expects named `dense` and `sparse` vectors. A
collection created with a previous or different vector schema must be migrated
or recreated and re-ingested before hybrid queries will work. Preserve or back
up existing data before replacing a collection.

## Embedding cache

Generated embeddings are cached in the SQLite file `embedding_cache.db` in the
process working directory. Cache keys are based on the configured embedding
model and normalized chunk text. Keep the cache file local to the environment;
it can be regenerated if removed.

## Current limitations

- The `/embeddings/upload` endpoint takes local filesystem paths rather than
  multipart file uploads.
- `/embeddings/all` and streaming responses are not implemented.
- Existing Qdrant collections are not automatically upgraded to the hybrid
  vector schema.
- The upload endpoint schedules ingestion in background tasks; its response
  confirms scheduling, not completion.
