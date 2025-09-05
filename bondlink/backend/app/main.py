from fastapi import FastAPI
from.core.database import engine, Base
from.api.endpoints import auth, users, trading, bonds

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="BondLink API",
    description="API for the BondLink tokenized corporate bond trading platform.",
    version="1.0.0",
)

# Include API routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(trading.router, prefix="/trading", tags=["trading"])
app.include_router(bonds.router, prefix="/bonds", tags=["bonds"])

@app.get("/", tags=["root"])
def read_root():
    return {"message": "Welcome to the BondLink API"}