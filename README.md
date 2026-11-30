# ALTA AI : Organizational Knowledge Assistant

A browser-based organizational knowledge assistant built with Streamlit. It supports document upload, extraction, chunking, vector indexing, semantic retrieval, conversational follow-ups, and source references. It uses Ollama for local or self-hosted chat and embeddings, with Pinecone for vector storage.

## Features
- Chat interface for questions about internal organizational knowledge.
- Admin-password-protected document upload panel.
- Supports PDF, DOCX, XLSX, CSV, TXT and Markdown.
- Embeddings stored in Pinecone with source and chunk metadata.
- Namespace selection for separating collections/departments.
- Retrieves relevant passages and cites document/passage labels.
- Uses a short recent conversation window for follow-up questions.
- Ollama can run locally or on a self-hosted server; Pinecone credentials remain server-side in Streamlit secrets.

## Requirements
- Python 3.10 or newer
- Ollama installed and running, with the configured chat and embedding models downloaded
- Pinecone account and API key
- Pinecone dense-vector index with **768 dimensions** and **cosine** metric when using the default `nomic-embed-text` embedding model

The default embedding model is `nomic-embed-text` (768 dimensions). Use the same embedding model for indexing and querying. If changing embedding models, make sure the Pinecone index dimension matches the model's output and re-index your documents. Existing vectors created with OpenAI embeddings are not compatible; create a matching index and re-upload/re-index documents.

## Local installation

### 1. Enter the project directory
```bash
cd alta_ai
```

### 2. Create a virtual environment
Windows PowerShell:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install and start Ollama
Install Ollama using the instructions at [ollama.com](https://ollama.com), start the Ollama service, then download the default models:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

### 4. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure secrets
Create `.streamlit/secrets.toml` and add:

```toml
OLLAMA_HOST = "http://localhost:11434"
PINECONE_API_KEY = "your-pinecone-key"
PINECONE_INDEX = "your-index-name"
PINECONE_NAMESPACE = "organization"
ADMIN_PASSWORD = "your-admin-password"
OLLAMA_CHAT_MODEL = "llama3.2"
OLLAMA_EMBEDDING_MODEL = "nomic-embed-text"
TOP_K = 5
```

`OLLAMA_HOST` must be reachable from the machine running Streamlit. If Streamlit runs in a container or on a hosted platform, `localhost` refers to that environment; configure a reachable Ollama server address instead. Do not expose an unauthenticated Ollama server directly to the public internet.

Never commit the real secrets file to GitHub.

### 6. Create the Pinecone index
Create a dense-vector index with:
- Dimension: 768 for the default `nomic-embed-text` model
- Metric: cosine
- Name matching `PINECONE_INDEX`

### 7. Run the application
```bash
streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`.

## Deploy to Streamlit Community Cloud

1. Create a private GitHub repository or use this public one for non-sensitive data.
2. Provide access to an Ollama server that is reachable from the Streamlit app; the default localhost address will not point to your computer when deployed.
3. Sign in to Streamlit Community Cloud and create an app.
4. Set the main file path to `app.py`.
5. Add the secrets in the app's **Secrets** settings, including the reachable `OLLAMA_HOST`.
6. Deploy.

For organizational or confidential documents, use appropriate identity management and data-protection controls.

## How retrieval works
1. User question is embedded using the configured Ollama embedding model.
2. Pinecone returns the top-k nearest passages from the selected namespace.
3. The passages are supplied to the Ollama chat model as evidence.
4. The model answers from retrieved evidence and cites document/passage labels.

## Important limitations
- Scanned PDFs require OCR before text can be extracted.
- This starter does not implement SSO or per-user authorization.
- Namespace selection is not authorization; production deployments need server-enforced access controls.
- Treat retrieved document text as untrusted content.
