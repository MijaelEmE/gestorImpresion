from pydantic import BaseModel

class TonerConfig(BaseModel):
    id: str
    name: str
    price_per_ml: float

class PaperConfig(BaseModel):
    id: str
    name: str
    cost_per_sheet: float
