from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.bid_schema import BidCreate
from app.services.bid_service import create_bid, get_bid
from app.services.auction_service import create_auction
from app.schemas.auction_schema import AuctionCreate
from app.db.database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/bids")
def create_new_bid(bid: BidCreate, db: Session = Depends(get_db)):
    return create_bid(db, bid.auction_id, bid.user_id, bid.amount)

@router.post("/auctions")
def create_new_auction(auction: AuctionCreate, db: Session = Depends(get_db)):
    return create_auction(db, auction.auction_id, auction.user_id, auction.amount)


@router.get("/bids")
def get_db_bid(bid: BidCreate, db: Session = Depends(get_db)):
    return get_bid(db, bid.auction_id, bid.user_id, bid.amount)