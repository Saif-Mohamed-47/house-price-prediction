# End-to-End Indian House Price Prediction Web App

A production-ready, full-stack Machine Learning web application for predicting Indian residential property prices based on ~187,000 real estate listings.

---

## 🏗️ Architecture Diagram

```
+------------------+       HTTP POST /api/v1/predict       +------------------------+
|                  | ------------------------------------> |                        |
|  React + TS      |                                       |  FastAPI Backend       |
|  Frontend        | <------------------------------------ |  (Lifespan ML Model)   |
|  (:5173)         |          JSON Response                |  (:8000)               |
+------------------+                                       +------------------------+
                                                                        |
                                                                        v
                                                           +------------------------+
                                                           | sklearn Pipeline (.pkl)|
                                                           | + OneHotEncoder + RF   |
                                                           +------------------------+
```

---

## 🛠️ Tech Stack
- **Machine Learning:** Python, Scikit-Learn (v1.9.0), Pandas, NumPy, Joblib, Random Forest Regressor
- **Backend:** FastAPI, Pydantic, Uvicorn, Pytest
- **Frontend:** React, TypeScript, Vite, Tailwind CSS, Lucide Icons, Axios

---

## 📁 Project Structure

```text
House_price/
├── notebooks/
│   ├── house_price_model.ipynb
│   └── eda_plots.png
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
│   ├── tests/test_prediction.py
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

## 📊 Dataset & Instructions
- **Dataset:** Kaggle "House Price" Dataset by Juhi Bhojani (~187,000 Indian property listings).
- **Download:** Place `house_prices.csv` in the root directory before running notebook training scripts.

---

## ⚙️ Setup & Installation Instructions

### 1. Backend Setup
```bash
cd backend
python -m venv .venv
# Activate virtual environment
# Windows: .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt

# Run FastAPI development server
uvicorn app.main:app --reload --port 8000
```

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Open [http://localhost:5173](http://localhost:5173) in your browser.

---

## 🔐 Environment Variables

### Backend (`backend/.env`)
| Variable | Default | Description |
| :--- | :--- | :--- |
| `API_V1_STR` | `/api/v1` | API version prefix |
| `PROJECT_NAME` | `House Price Prediction API` | Application name |
| `DEBUG` | `false` | Debug mode |

### Frontend (`frontend/.env`)
| Variable | Default | Description |
| :--- | :--- | :--- |
| `VITE_API_BASE_URL` | `http://localhost:8000` | Backend API URL |

---

## 🔌 API Reference

### Health Check
- **GET** `/health`
- **Response:** `{"status": "ok"}`

### Predict House Price
- **POST** `/api/v1/predict`
- **Request Body:**
```json
{
  "location": "thane",
  "carpet_area_sqft": 1200,
  "floor_num": 3,
  "bathroom": 2,
  "balcony": 1,
  "furnishing": "Semi-Furnished",
  "transaction": "Resale",
  "ownership": "Freehold",
  "facing": "East"
}
```
- **Response:**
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
  "carpet_area_sqft": 1200,
  "floor_num": 3,
  "bathroom": 2,
  "balcony": 1,
  "furnishing": "Semi-Furnished",
  "transaction": "Resale",
  "ownership": "Freehold",
  "facing": "East"
}'
```

---

## 📈 Model Evaluation Metrics
- **Linear Regression (Baseline):** MAE = ₹ 4.15M | RMSE = ₹ 6.70M | R² = 0.6908
- **Random Forest Regressor (Raw):** MAE = ₹ 1.09M | RMSE = ₹ 3.31M | R² = **0.9243**
- **Random Forest Regressor (Log1p):** MAE = **₹ 1.08M** | RMSE = ₹ 3.45M | R² = 0.9181
- **5-Fold Cross-Validation R² Mean:** **0.8812**

---

## 📸 Screenshots Placeholder
*(Insert application UI and EDA plots screenshots here)*
