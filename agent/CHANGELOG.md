# Changelog

Project changes are listed in chronological order. This history starts with the
initial project scaffold.

## 2026-12-27

### Add reranking to question answering (`2ebd8e3`)

- Added provider-based reranking with Voyage `rerank-3` and Cohere
  `rerank-v3.5` implementations, selected according to the configured
  embedding provider.
- Updated question answering to rerank the hybrid-search candidates and use
  the top five results to build the answer context.
- Increased the Qdrant hybrid-search candidate limit from five to ten before
  reranking.
- Return the retrieved Qdrant points from hybrid search so reranked results can
  be mapped back to their payloads.

## 2026-12-26

### Agent setup documentation (`58cdb4c`)

- Added setup notes to the agent README.

### Hybrid dense and sparse retrieval (`b7fcf34`)

- Added named dense and sparse vectors to the Qdrant collection schema.
- Added Qdrant BM25 sparse-vector generation during ingestion.
- Combined dense and sparse candidate searches with reciprocal rank fusion
  (RRF), preserving metadata filters and returning payloads.
- Added the sparse-vector model setting for development and production
  configurations.
- Recorded keyword-search cases in the agent test-case notes.

## 2026-12-24

### Company metadata search index (`b6eee56`)

- Added a lowercase, word-tokenized Qdrant text index for the company payload
  field.
- Updated metadata filtering and query construction to support company text
  matching and optional document metadata filters.
- Adjusted embedding configuration and provider settings for the updated
  metadata/query behavior.

### Embedding cache and configuration (`3cd96b0`)

- Added SQLite-backed caching for generated document embeddings.
- Added shared batching and rate-limit handling for embedding providers.
- Added development/production configuration for provider, model, and vector
  dimensions.

## 2026-12-23

### Voyage and Cohere embedding providers (`e12309b`)

- Added separate Voyage and Cohere embedding provider implementations.
- Selected the embedding provider through environment-based configuration and
  added provider dependencies.
- Updated ingestion and vector storage to use the selected embedding provider.

## 2026-12-22

### Multiple-file ingestion and metadata (`bb0e34c`)

- Expanded embedding ingestion to process multiple files.
- Updated ingestion, metadata extraction, query flow, and API routes for the
  multi-file workflow.
- Expanded the document metadata model and Qdrant payload handling.
- Updated notebooks and added a test-case note.

## 2026-12-20

### Extract and use document metadata (`2a8b8e1`)

- Added structured financial-document metadata extraction.
- Stored extracted metadata with document chunks and used it to filter queries.
- Added ingestion and query state models and updated the parser, chunker,
  prompts, and API routes.
- Added a metadata exploration notebook.

## 2026-12-19

### Repository layout (`efa69fd`)

- Renamed `agent-app` to `agent` and moved the application into the `agent/app`
  package layout.
- Added backend and frontend directories and updated package/build
  configuration and imports.

## 2026-12-18

### Initial RAG service (`cc43149`)

- Added PDF parsing and chunking, embedding generation, and Qdrant storage and
  retrieval.
- Added FastAPI endpoints for embedding ingestion and question answering, plus
  a health endpoint.
- Added the LLM prompt and response-generation flow, dependencies, and an
  initial chunking notebook.

## 2026-12-17

### Initial project scaffold (`933e9f5`)

- Added the initial Python project structure, package metadata, environment
  example, and repository README.
