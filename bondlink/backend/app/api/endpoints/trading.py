from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from... import schemas, crud, models
from..dependencies import get_db, get_current_active_user
from...core.matching_engine import matching_engine

router = APIRouter()

@router.post("/orders", response_model=schemas.Order)
def create_order(
    order: schemas.OrderCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_active_user)
):
    if current_user.kyc_status!= "validated":
        raise HTTPException(status_code=403, detail="KYC not validated")

    if order.order_type == schemas.OrderType.LIMIT and order.price is None:
        raise HTTPException(status_code=400, detail="Price is required for LIMIT orders")

    # Create order in DB with PENDING status
    db_order = crud.order.create_with_owner(db=db, obj_in=order, owner_id=current_user.id)

    # Submit order to the matching engine
    # The engine will modify the order object's status and remaining quantity in-memory
    trades = matching_engine.process_order(db_order)

    # In a real system, process trades:
    # 1. Create Trade records in the DB
    # 2. Update user wallet balances (fiat and token)
    # 3. Trigger on-chain settlement via a separate service
    print(f"Generated trades for Order ID {db_order.id}: {trades}")

    # Update the final state of the order in the DB
    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    return db_order