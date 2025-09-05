from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from... import crud, models, schemas
from..dependencies import get_db

router = APIRouter()

@router.post("/", response_model=schemas.Bond)
def create_bond(bond: schemas.BondCreate, db: Session = Depends(get_db)):
    # In a real system, this would be a privileged endpoint
    db_bond = db.query(models.Bond).filter(models.Bond.isin == bond.isin).first()
    if db_bond:
        raise HTTPException(status_code=400, detail="Bond with this ISIN already exists")
    return crud.bond.create(db=db, obj_in=bond)

@router.get("/", response_model=List)
def read_bonds(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    bonds = crud.bond.get_multi(db, skip=skip, limit=limit)
    return bonds