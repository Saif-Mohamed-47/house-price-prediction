# examples — the app running

Captured on 2026-12-11 from the real stack: the FastAPI backend serving `backend/models/house_price.pkl` and the
Vite frontend talking to it.

| File | What it shows |
| --- | --- |
| [`screenshots/form.png`](screenshots/form.png) | The form filled in, before submitting |
| [`screenshots/result.png`](screenshots/result.png) | The valuation the model returned for that form: ₹54.03 Lac for a 1050 sqft semi-furnished resale flat on floor 4 in Ahmedabad |
| [`api-responses.json`](api-responses.json) | Three `POST /api/v1/predict` calls with their exact request bodies and responses |
| [`run-log.txt`](run-log.txt) | The same calls as curl commands with their output |

## Reproduce it

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --port 8000

cd ../frontend
npm install
VITE_API_BASE_URL=http://127.0.0.1:8000 npm run dev
```

## Two things you should know before running it

1. **`backend/requirements.txt` pins Python 3.12+ versions.** `scikit-learn==1.9.0`, `pandas==3.0.5` and
   `numpy==2.5.1` are published, but they require Python 3.11+ (numpy 2.5 requires 3.12+), so on Python 3.10 or 3.11
   `pip install -r` stops with "No matching distribution found". The pins are kept as they are, and the backend now
   targets Python 3.12+ (the `Dockerfile` uses `python:3.12-slim`). On Python 3.12 the install is clean and the
   pickled pipeline loads with no `InconsistentVersionWarning`, because the pickle was written by scikit-learn 1.9.0.
2. **The frontend had no styling pipeline.** Every component is written with Tailwind classes, but `package.json`
   had no `tailwindcss`, `vite.config.ts` had no Tailwind plugin and `index.css` never imported it, so the app
   rendered as unstyled HTML. These examples were captured after adding `tailwindcss` + `@tailwindcss/vite` and
   `@import "tailwindcss";` to `src/index.css`; that is the only change made to the frontend.
