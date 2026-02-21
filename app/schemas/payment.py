from pydantic import BaseModel
from typing import Optional

class OrderCreate(BaseModel):
    amount: int  # in paise (e.g., 50000 for 500.00)
    currency: str = "INR"
    receipt: Optional[str] = None
    notes: Optional[dict] = None

class OrderResponse(BaseModel):
    id: str
    entity: str
    amount: int
    amount_paid: int
    amount_due: int
    currency: str
    receipt: Optional[str] = None
    status: str
    attempts: int
    notes: Optional[dict] = None
    created_at: int

class PaymentVerify(BaseModel):
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str
