
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Enterprise Order Processing API")


class Order(BaseModel):
    order_id: str = Field(..., min_length=1)
    customer_id: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)
    currency: str = Field(default="INR", min_length=3, max_length=3)


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/orders")
def create_order(order: Order):
    return {
        "message": "Order validated successfully",
        "order_id": order.order_id,
        "customer_id": order.customer_id,
        "amount": order.amount,
        "currency": order.currency
    }
