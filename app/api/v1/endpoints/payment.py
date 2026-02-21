from fastapi import APIRouter, Depends
from app.schemas.payment import OrderCreate, OrderResponse, PaymentVerify
from app.services.razorpay_service import RazorpayService

router = APIRouter()
razorpay_service = RazorpayService()

@router.post("/create-order", response_model=OrderResponse)
async def create_order(order_data: OrderCreate):
    return razorpay_service.create_order(order_data)

@router.post("/verify-payment")
async def verify_payment(verify_data: PaymentVerify):
    return razorpay_service.verify_payment(verify_data)
