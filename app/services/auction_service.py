from sqlalchemy.orm import Session
from app.models import bid
from app.models.Auction import Auction
from app.models.bid import Bid
from datetime import datetime

def create_auction(db: Session, auction_id: int, user_id: int, amount: float):
    # AINDA SIMPLES (vamos melhorar depois com concorrência)
    
    auction = Auction(
        auction_id=auction_id,
        user_id=user_id,
        amount=amount,
        created_at=datetime.now()
    )

    db.add(auction)
    db.commit()
    db.refresh(auction)

    return auction