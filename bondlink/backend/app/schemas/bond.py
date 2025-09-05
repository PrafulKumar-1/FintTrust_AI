from pydantic import BaseModel
from datetime import date

class BondBase(BaseModel):
    isin: str
    name: str
    issuer: str
    face_value: int
    coupon_rate: float
    maturity_date: date
    credit_rating: str | None = None

class BondCreate(BondBase):
    pass

class Bond(BondBase):
    class Config:
        orm_mode = True