from pydantic import BaseModel

class BidCreate(BaseModel):
    bid_id: int
    auction_id: int
    user_id: int
    amount: float