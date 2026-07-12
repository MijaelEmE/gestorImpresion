from fastapi import FastAPI
from src.api.v1 import quotes, admin

app = FastAPI(title="PrintCost Pro API")

app.include_router(quotes.router, prefix="/api/v1/quotes", tags=["quotes"])
app.include_router(admin.router, prefix="/api/v1/admin", tags=["admin"])

@app.get("/")
def read_root():
    return {"Hello": "PrintCost Pro"}
