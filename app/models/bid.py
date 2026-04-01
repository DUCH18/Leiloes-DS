from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from app.db.database import Base

class Bid(Base):
    __tablename__ = "bids"

    id = Column(Integer, primary_key=True, index=True)
    auction_id = Column(Integer, ForeignKey("auctions.id"))
    user_id = Column(Integer)
    amount = Column(Float)
    created_at = Column(DateTime)

    




