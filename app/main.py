from fastapi import FastAPI
from app.api import bid_routes
from app.db.database import Base, engine

app = FastAPI()

# cria tabelas (simples por enquanto)
Base.metadata.create_all(bind=engine)

app.include_router(bid_routes.router)

@app.get("/")
def root():
    return {"message": "Auction API running"}