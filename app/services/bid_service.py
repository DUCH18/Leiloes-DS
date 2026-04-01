from sqlalchemy.orm import Session
from app.models.bid import Bid
from datetime import datetime

def create_bid(db: Session, auction_id: int, user_id: int, amount: float):
    # AINDA SIMPLES (vamos melhorar depois com concorrência)
    
    bid = Bid(
        auction_id=auction_id,
        user_id=user_id,
        amount=amount,
        created_at=datetime.now()
    )

    db.add(bid)
    db.commit()
    db.refresh(bid)

    return bid

def get_bid(db: Session, auction_id: int, user_id: int, amount: float):
    return db.query(Bid).filter(Bid.auction_id == auction_id, Bid.user_id == user_id, Bid.amount == amount).first()