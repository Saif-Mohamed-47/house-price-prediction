from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    location: str = Field(..., description="Property location name")
    carpet_area_sqft: float = Field(..., gt=0, description="Carpet area in square feet")
    floor_num: float = Field(..., description="Floor number (0 for Ground, -1 for Basement)")
    bathroom: float = Field(..., ge=1, description="Number of bathrooms")
    balcony: float = Field(..., ge=0, description="Number of balconies")
    furnishing: str = Field(..., description="Furnishing status (e.g. Unfurnished, Semi-Furnished, Furnished)")
    transaction: str = Field(..., description="Transaction type (e.g. Resale, New Property)")
    ownership: str = Field(..., description="Ownership type (e.g. Freehold, Leasehold)")
    facing: str = Field(..., description="Facing direction (e.g. East, North, West, South)")

class PredictionResponse(BaseModel):
    predicted_price: float = Field(..., description="Predicted price in Indian Rupees (INR)")
    formatted_price: str = Field(..., description="Formatted price string (e.g. ₹ 42.5 Lac)")
