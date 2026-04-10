from pydantic import BaseModel
from typing import List
from decimal import Decimal

class SettlementTransferResponse(BaseModel):
    from_user_id: str
    to_user_id: str
    amount: Decimal

    class Config:
        from_attributes = True

class SettlementResponse(BaseModel):
    group_id: str
    total_amount: Decimal
    transfers: List[SettlementTransferResponse]

    class Config:
        from_attributes = True
