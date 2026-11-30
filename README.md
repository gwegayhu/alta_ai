# ALTA Organizational Knowledge Assistant (Pinecone + OpenAI)

A browser-based organizational knowledge assistant built with Streamlit. It supports document upload, extraction, chunking, vector indexing, semantic retrieval, conversational follow-ups, and source references.

## Features
- Chat interface for questions about internal organizational knowledge.
- Admin-password-protected document upload panel.
- Supports PDF, DOCX, XLSX, CSV, TXT and Markdown.
- Embeddings stored in Pinecone with source and chunk metadata.
- Namespace selection for separating collections/departments.
- Retrieves relevant passages and cites document/passage labels.
- Uses a short recent conversation window for follow-up questions.
- API keys remain server-side in Streamlit secrets.

## Requirements
- Python 3.10 or newer
- OpenAI API key with API billing/credits enabled
- Pinecone account and API key
- Pinecone dense-vector index with **1536 dimensions** and **cosine** metric

The default embedding model is `text-embedding-3-small` (1536 dimensions). Use the same embedding model for indexing and querying.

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

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure secrets
Create `.streamlit/secrets.toml` and add:

```toml
OPENAI_API_KEY = "your-openai-key"
PINECONE_API_KEY = "your-pinecone-key"
PINECONE_INDEX = "your-index-name"
PINECONE_NAMESPACE = "organization"
ADMIN_PASSWORD = "your-admin-password"
OPENAI_CHAT_MODEL = "gpt-4.1-mini"
OPENAI_EMBEDDING_MODEL = "text-embedding-3-small"
TOP_K = 5
```

Never commit the real secrets file to GitHub.

### 5. Create the Pinecone index
Create a dense-vector index with:
- Dimension: 1536
- Metric: cosine
- Name matching `PINECONE_INDEX`

### 6. Run the application
```bash
streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`.

## Deploy to Streamlit Community Cloud

1. Create a private GitHub repository or use this public one for non-sensitive data.
2. Sign in to Streamlit Community Cloud and create an app.
3. Set the main file path to `app.py`.
4. Add the secrets in the app's **Secrets** settings.
5. Deploy.

For organizational or confidential documents, use appropriate identity management and data-protection controls.

## How retrieval works
1. User question is embedded with OpenAI.
2. Pinecone returns the top-k nearest passages from the selected namespace.
3. The passages are supplied to the chat model as evidence.
4. The model answers from retrieved evidence and cites document/passage labels.

## Important limitations
- Scanned PDFs require OCR before text can be extracted.
- This starter does not implement SSO or per-user authorization.
- Namespace selection is not authorization; production deployments need server-enforced access controls.
- Treat retrieved document text as untrusted content.
