from pydantic import BaseModel, Field
from typing import Optional


class BillExtraction(BaseModel):
    bill_id: Optional[str] = Field(None)
    bill_amount: Optional[float] = Field(None)
    bill_date: Optional[str] = Field(None)     
    due_date: Optional[str] = Field(None)      
    billing_period: Optional[str] = Field(None)
    provider: Optional[str] = Field(None)
    customer_name: Optional[str] = Field(None)
