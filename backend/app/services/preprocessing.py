import json
import os
import pandas as pd
from backend.app.schemas.prediction import PredictionRequest

# Load allowed locations
LOCATIONS_PATH = os.path.join(os.path.dirname(__file__), "../../models/locations.json")
if os.path.exists(LOCATIONS_PATH):
    with open(LOCATIONS_PATH, 'r') as f:
        VALID_LOCATIONS = set(json.load(f))
else:
    VALID_LOCATIONS = set()

def preprocess_input(data: PredictionRequest) -> pd.DataFrame:
    loc = data.location if data.location in VALID_LOCATIONS else "other"
    
    row_data = {
        'location_grouped': [loc],
        'carpet_area_sqft': [data.carpet_area_sqft],
        'floor_num': [data.floor_num],
        'Bathroom': [data.bathroom],
        'Balcony': [data.balcony],
        'furnishing': [data.furnishing],
        'transaction': [data.transaction],
        'ownership': [data.ownership],
        'facing': [data.facing]
    }
    
    return pd.DataFrame(row_data)
