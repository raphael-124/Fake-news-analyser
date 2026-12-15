from pydantic import BaseModel
from typing import Literal, Optional

ModelType = Literal["logistic", "random_forest", "transformer"]

class TextRequest(BaseModel):
    text: str
    model_type: ModelType = "logistic"

class UrlRequest(BaseModel):
    url: str
    model_type: ModelType = "logistic"

class PredictionResponse(BaseModel):
    prediction: str
    confidence: float
    scraped_text_preview: Optional[str] = None
    error: Optional[str] = None
