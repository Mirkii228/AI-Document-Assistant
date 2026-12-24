# AI Document Assistant

A local AI-powered document question-answering application
built using Retrieval-Augmented Generation (RAG).

## Features

- PDF document upload and text extraction
- Text chunking with overlapping segments
- Semantic search using vector embeddings
- Cosine similarity-based retrieval
- Local LLM inference using Ollama
- Answers with source page references
- Interactive web interface
- No paid API required

## Tech Stack

- Python 3.12
- FastAPI
- Ollama
- Qwen2.5 3B
- EmbeddingGemma
- NumPy
- PyPDF
- HTML, CSS, JavaScript

## Architecture

```mermaid
flowchart TD
    A[PDF Document] --> B[Text Extraction]
    B --> C[Chunking]
    C --> D[EmbeddingGemma]
    D --> E[In-Memory Vector Storage]
    F[User Question] --> G[Question Embedding]
    G --> H[Cosine Similarity Search]
    E --> H
    H --> I[Top 3 Relevant Chunks]
    I --> J[Qwen2.5 LLM]
    F --> J
    J --> K[Answer and Sources]
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Mirkii228/AI-Document-Assistant.git
cd AI-Document-Assistant
```

### 2. Set up Python environment (Windows)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 3. Install Ollama and download models

Download Ollama from https://ollama.com/download

```bash
ollama pull embeddinggemma
ollama pull qwen2.5:3b
```

### 4. Run the application

```bash
python -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs

## Usage

1. Upload a text-based PDF document.
2. Wait for the document to be processed.
3. Ask a question about its contents.
4. Review the generated answer and retrieved sources.

## Current Limitations

- Supports text-based PDF documents only.
- Documents and embeddings are stored in memory.
- Each question is processed independently.
- AI-generated answers may require verification.

## Future Improvements

- Persistent vector database
- Conversation memory
- OCR support
- Multiple document retrieval
- Docker deployment
- Automated RAG evaluation

## Author

Mirkamol Mirjalilov

Computer and Information Engineering student
at INHA University in Tashkent.