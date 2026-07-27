import os
import joblib
import numpy as np
import pandas as pd
from backend.app.services.preprocessing import preprocess_input
from backend.app.schemas.prediction import PredictionRequest

class ModelService:
    def __init__(self):
        self.model = None

    def load_model(self):
        model_path = os.path.join(os.path.dirname(__file__), "../../models/house_price.pkl")
        if os.path.exists(model_path):
            self.model = joblib.load(model_path)
        else:
            raise FileNotFoundError(f"Model file not found at {model_path}")

    def predict(self, data: PredictionRequest) -> float:
        if self.model is None:
            self.load_model()
        
        df = preprocess_input(data)
        preds_log = self.model.predict(df)
        # Since winning model was trained on log1p(y)
        predicted_price = float(np.expm1(preds_log[0]))
        return max(0.0, predicted_price)

model_service = ModelService()
