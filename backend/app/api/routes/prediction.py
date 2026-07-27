from fastapi import APIRouter, HTTPException
from backend.app.schemas.prediction import PredictionRequest, PredictionResponse
from backend.app.services.inference import model_service
from backend.app.utils.logging_config import logger

router = APIRouter()

def format_price(amount: float) -> str:
    if amount >= 1e7:
        return f"₹ {amount / 1e7:.2f} Cr"
    elif amount >= 1e5:
        return f"₹ {amount / 1e5:.2f} Lac"
    else:
        return f"₹ {amount:,.0f}"

@router.post("/predict", response_model=PredictionResponse)
def predict_house_price(request: PredictionRequest):
    try:
        predicted_price = model_service.predict(request)
        formatted = format_price(predicted_price)
        logger.info(f"Prediction made successfully: {predicted_price} ({formatted})")
        return PredictionResponse(
            predicted_price=round(predicted_price, 2),
            formatted_price=formatted
        )
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
