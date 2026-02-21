import razorpay
from app.core.config import get_settings
from app.schemas.payment import OrderCreate, PaymentVerify
from fastapi import HTTPException

settings = get_settings()

class RazorpayService:
    def __init__(self):
        self.client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

    def create_order(self, order_data: OrderCreate):
        data = {
            "amount": order_data.amount,
            "currency": order_data.currency,
            "receipt": order_data.receipt,
            "notes": order_data.notes or {}
        }
        try:
            order = self.client.order.create(data=data)
            return order
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))

    def verify_payment(self, verify_data: PaymentVerify):
        params_dict = {
            'razorpay_order_id': verify_data.razorpay_order_id,
            'razorpay_payment_id': verify_data.razorpay_payment_id,
            'razorpay_signature': verify_data.razorpay_signature
        }
        try:
            self.client.utility.verify_payment_signature(params_dict)
            return {"status": "success", "message": "Payment verified successfully"}
        except razorpay.errors.SignatureVerificationError:
            raise HTTPException(status_code=400, detail="Invalid signature")
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))
