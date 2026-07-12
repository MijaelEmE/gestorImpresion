from fastapi import FastAPI

app = FastAPI(title="PrintCost Pro API")

@app.get("/")
def read_root():
    return {"Hello": "PrintCost Pro"}
