from pydantic import BaseModel, Field
from enum import Enum
from typing import Optional

class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class OrderType(str, Enum):
    LIMIT = "LIMIT"
    MARKET = "MARKET"

class OrderBase(BaseModel):
    bond_isin: str = Field(..., min_length=12, max_length=12)
    side: OrderSide
    order_type: OrderType
    quantity: float = Field(..., gt=0)
    price: Optional[float] = Field(None, gt=0)

class OrderCreate(OrderBase):
    pass

class Order(OrderBase):
    id: int
    owner_id: int
    status: str

    class Config:
        orm_mode = True