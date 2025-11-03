# Architectural AI Agent – MVP

This repo contains a ready-to-run MVP skeleton that provides a generation →
estimation → compliance flow and a small Streamlit UI.

Quick start (PowerShell):

```pwsh
# 1) unzip your processed dataset into data/processed
#    unzip processed_data.zip -d data/processed

# 2) create venv and install
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 3) run the UI
streamlit run ui/app.py
```

Notes:
- The generator requires PyTorch; you can run `src/generation/train.py` on a GPU
  runtime (Colab) to produce `src/generation/generator.pth` for the UI.
- I did not delete your existing `requirements.txt`. If you want me to overwrite
  it with the suggested dependency list, say so and I will add it.

New: React + FastAPI frontend
--------------------------------
I added a small FastAPI backend at `ui/backend.py` and a React frontend scaffold at `ui/frontend/`.

Quick start (PowerShell) — backend

```pwsh
# 1) create venv & install
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 2) run FastAPI backend (dev)
uvicorn ui.backend:app --reload --port 8000
```

Quick start — frontend (requires Node.js >=16)

```pwsh
cd ui\frontend
# install node deps
npm install
# run dev server (Vite)
npm run dev
```

The React app will run at `http://localhost:5173` by default and will call the
backend at `http://localhost:8000/api/` to generate plans, estimate materials, and run compliance checks.

If you want, I can:
- Add a small npm script to concurrently run backend + frontend
- Create a simple Docker setup
- Improve the fallback generated image to be thresholded/plan-like
