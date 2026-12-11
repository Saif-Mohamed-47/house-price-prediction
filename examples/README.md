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

1. **`backend/requirements.txt` pins versions that do not exist.** It asks for `scikit-learn==1.9.0`,
   `pandas==3.0.5` and `numpy==2.5.1`; the newest scikit-learn published is 1.7.2, so `pip install -r` fails
   outright. The screenshots and API responses above were produced with the newest available versions
   (scikit-learn 1.7.2, pandas 2.3.3, numpy 2.2.6). The pickled pipeline was written by scikit-learn 1.9.0, so
   loading it prints `InconsistentVersionWarning` and the numbers should be treated as approximate until the model
   is re-exported with the pinned version. That pin is the one thing that needs fixing in this repo.
2. **The frontend had no styling pipeline.** Every component is written with Tailwind classes, but `package.json`
   had no `tailwindcss`, `vite.config.ts` had no Tailwind plugin and `index.css` never imported it, so the app
   rendered as unstyled HTML. These examples were captured after adding `tailwindcss` + `@tailwindcss/vite` and
   `@import "tailwindcss";` to `src/index.css`; that is the only change made to the frontend.
