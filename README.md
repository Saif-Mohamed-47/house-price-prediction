# End-to-End Indian House Price Prediction ML Web App

## 📝 Project Overview
This project is a complete, production-ready end-to-end Machine Learning web application designed to predict residential property prices across India. The predictive engine is trained on the Kaggle **"House Price" Dataset** by Juhi Bhojani, comprising approximately 187,000 real estate listings. The system features a robust data cleaning and feature engineering pipeline, a high-performance Random Forest regression model (`R² ~0.92`), a FastAPI backend service with lifespan model loading, and a modern React + TypeScript + Vite frontend styled with Tailwind CSS.

## 👀 See it working

- [`examples/screenshots/`](examples/screenshots): the form and the valuation it returned, captured from the app running locally (₹54.03 Lac for a 1050 sqft semi-furnished resale flat in Ahmedabad).
- [`examples/api-responses.json`](examples/api-responses.json): three real `POST /api/v1/predict` calls with their exact bodies and responses.

*The frontend originally had no Tailwind pipeline wired up, so it rendered unstyled; the fix is recorded in [`examples/README.md`](examples/README.md).*

---

## 🏗️ Architecture Diagram

```mermaid
graph TD
    A[Kaggle Dataset: house_prices.csv] -->|Notebook Training| B(notebooks/house_price_model.ipynb)
    B -->|Export Artifacts| C(models/house_price.pkl)
    C -->|Startup Lifespan| D[FastAPI Backend :8000]
    D -->|POST /api/v1/predict| E[React + TS Frontend :5173]
```

---

## 🛠️ Tech Stack
- **Machine Learning:** Python 3.12+, Scikit-Learn (v1.9.0), Pandas, NumPy, Joblib, Random Forest Regressor
- **Backend:** FastAPI, Pydantic, Uvicorn, Pytest, Python-Dotenv
- **Frontend:** React, TypeScript, Vite, Tailwind CSS, Lucide Icons, Axios

---

## 📁 Project Structure

```text
House_price/
├── notebooks/
│   ├── house_price_model.ipynb
│   ├── eda_plots.png
│   └── pred_vs_actual.png
├── models/
│   ├── house_price.pkl
│   └── locations.json
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/routes/prediction.py
│   │   ├── core/config.py
│   │   ├── schemas/prediction.py
│   │   ├── services/{preprocessing.py, inference.py}
│   │   └── utils/logging_config.py
│   ├── models/
│   │   ├── house_price.pkl
│   │   └── locations.json
│   ├── tests/
│   │   └── test_prediction.py
│   ├── requirements.txt
│   ├── .env.example
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── api/predictionClient.ts
│   │   ├── components/PredictionForm.tsx
│   │   ├── pages/{HomePage.tsx, ResultPage.tsx, NotFoundPage.tsx}
│   │   ├── types/prediction.ts
│   │   ├── data/locations.json
│   │   └── App.tsx
│   ├── .env
│   ├── .env.example
│   └── package.json
├── .gitignore
└── README.md
```

---

## 📊 Dataset & Download Instructions
- **Dataset Source:** [Kaggle House Price Dataset by Juhi Bhojani](https://www.kaggle.com/) (~187,000 Indian property listings).
- **Download Instructions:**
  To download the dataset using the Kaggle CLI:
  ```bash
  kaggle datasets download -d juhibhojani/house-price
  unzip house-price.zip -d .
  ```
  Ensure `house_prices.csv` is placed in the root `House_price/` directory before running notebook training scripts.

---

## ⚙️ Setup & Installation Instructions

### 1. Backend Setup
**Requires Python 3.12 or newer** (`scikit-learn` 1.9 needs 3.11+, `numpy` 2.5 needs 3.12+; on Python 3.10/3.11 `pip install -r requirements.txt` fails with "No matching distribution found").
```bash
cd backend
python3.12 -m venv .venv
# Activate virtual environment
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt

# Run FastAPI development server (Must be run from inside backend/)
uvicorn app.main:app --reload --port 8000
```
> **Note:** All internal imports in the backend use relative package imports (`from app...` instead of `from backend.app...`) so that running `uvicorn app.main:app --reload` from inside `backend/` resolves correctly.

### 2. Frontend Setup
```bash
cd frontend
npm install
# Ensure .env exists with VITE_API_BASE_URL=http://localhost:8000
npm run dev
```
Open [http://localhost:5173](http://localhost:5173) in your browser.

---

## 🔐 Environment Variables Table

### Backend (`backend/.env`)
| Variable | Default | Description |
| :--- | :--- | :--- |
| `API_V1_STR` | `/api/v1` | API router version prefix |
| `PROJECT_NAME` | `House Price Prediction API` | FastAPI application name |
| `DEBUG` | `false` | Debug logging mode |

### Frontend (`frontend/.env`)
| Variable | Default | Description |
| :--- | :--- | :--- |
| `VITE_API_BASE_URL` | `http://localhost:8000` | FastAPI Backend base URL |

---

## 🔌 API Reference

### Health Check
- **GET** `/health`
- **Response:**
  ```json
  {"status": "ok"}
  ```

### Predict House Price
- **POST** `/api/v1/predict`
- **Request Body (`PredictionRequest`):**
  ```json
  {
    "location": "thane",
    "carpet_area_sqft": 1200.0,
    "floor_num": 3.0,
    "bathroom": 2.0,
    "balcony": 1.0,
    "furnishing": "Semi-Furnished",
    "transaction": "Resale",
    "ownership": "Freehold",
    "facing": "East"
  }
  ```
- **Response (`PredictionResponse`):**
  ```json
  {
    "predicted_price": 8550000.0,
    "formatted_price": "₹ 85.50 Lac"
  }
  ```

### cURL Example
```bash
curl -X 'POST' \
  'http://localhost:8000/api/v1/predict' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "location": "thane",
  "carpet_area_sqft": 1200.0,
  "floor_num": 3.0,
  "bathroom": 2.0,
  "balcony": 1.0,
  "furnishing": "Semi-Furnished",
  "transaction": "Resale",
  "ownership": "Freehold",
  "facing": "East"
}'
```

---

## 📈 Model Evaluation Metrics

| Model | MAE (INR) | RMSE (INR) | R² Score |
| :--- | :--- | :--- | :--- |
| **Linear Regression (Baseline)** | ₹ 4,154,046 | ₹ 6,696,445 | 0.6908 |
| **Random Forest Regressor (Raw)** | ₹ 1,085,079 | ₹ 3,312,893 | **0.9243** |
| **Random Forest Regressor (Log1p)** | **₹ 1,077,245** | ₹ 3,445,827 | 0.9181 |
| **5-Fold Cross-Validation R² Mean** | — | — | **0.8812** |

### Model Winner Justification
The **Random Forest Regressor** significantly outperforms the Linear Regression baseline by capturing complex, non-linear feature interactions between property location premiums, carpet area scaling, and amenity counts. The model achieves an impressive test $R^2$ of ~0.92 and low median absolute error (MAE ~₹ 1.08M), making it highly reliable for Indian residential property valuations.

---

## ⚠️ Known Issues & Technical Notes
1. **Import Path Resolution:** Backend internal modules use `from app...` instead of `from backend.app...`. This ensures seamless execution when starting Uvicorn from inside the `backend/` directory (`uvicorn app.main:app --reload`).
2. **TypeScript `verbatimModuleSyntax`:** All frontend type imports across API clients and components explicitly use `import type { ... }` to comply with strict TypeScript Vite settings.
3. **Python Version:** the pinned backend stack needs Python 3.12+; the `Dockerfile` uses `python:3.12-slim`.
4. **Model Artifact Size:** `models/house_price.pkl` is ~29.8 MB (under the 50MB git tracking threshold) and is checked into version control so the backend functions out-of-the-box upon cloning.

---

## 📸 Screenshots Placeholder
*(Screenshots of the React Web App interface and Jupyter Notebook EDA plots will be added here)*
