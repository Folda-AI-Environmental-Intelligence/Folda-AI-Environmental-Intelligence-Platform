# Folda Backend

FastAPI service for Folda's ReSourceIQ, Upura, Knode, Vecta, and impact reporting APIs.

## Run Locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

API docs will be available at `http://localhost:8000/docs`.
