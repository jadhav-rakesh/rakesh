from fastapi import FastAPI
from app.routers.bill_router import router as bill_router

app = FastAPI(
    title="Bill Extraction Service",
    version="1.0.0",
    description="API to extract text, parse bill fields using OpenAI, and map to PMS format."
)

app.include_router(bill_router, prefix="/api/bills", tags=["Bill Parsing"])
