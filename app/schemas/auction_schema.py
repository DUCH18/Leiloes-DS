from pydantic import BaseModel


class AuctionCreate(BaseModel):
    auction_id: int
    user_id: int
    amount: float