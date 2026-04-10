from pydantic import BaseModel, Field, root_validator
from datetime import datetime
from typing import List, Optional, Literal
from decimal import Decimal

SplitType = Literal["equal", "percentage", "amount", "custom"]

class TransactionSplitItem(BaseModel):
    user_id: str = Field(..., min_length=1)
    amount: Optional[Decimal] = None
    percentage: Optional[Decimal] = None

    @root_validator(skip_on_failure=True)
    def validate_split_item(cls, values):
        amount, percentage = values.get("amount"), values.get("percentage")
        if amount is None and percentage is None:
            raise ValueError("amount 或 percentage 必須提供一項")
        if amount is not None and amount < 0:
            raise ValueError("amount 必須為非負數")
        if percentage is not None and (percentage < 0 or percentage > 100):
            raise ValueError("percentage 必須在 0-100 之間")
        return values

class TransactionCreate(BaseModel):
    group_id: str = Field(..., min_length=1)
    payer_id: str = Field(..., min_length=1)
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    amount: Decimal = Field(..., gt=0)
    currency: str = Field("TWD", max_length=10)
    split_type: SplitType = Field("equal")
    participants: List[str] = Field(..., min_items=1)
    splits: Optional[List[TransactionSplitItem]] = None

    @root_validator(skip_on_failure=True)
    def validate_splits(cls, values):
        split_type = values.get("split_type")
        splits = values.get("splits")
        participants = values.get("participants")

        if split_type in ("percentage", "amount", "custom") and not splits:
            raise ValueError("指定分帳類型時，splits 配置不能為空")
        if split_type == "equal" and splits:
            raise ValueError("equal 分帳類型不需要傳入 splits")
        if split_type == "percentage" and splits:
            total = sum(item.percentage or 0 for item in splits)
            if total != 100:
                raise ValueError("percentage 分帳比例總和必須為 100")
        if split_type == "amount" and splits:
            total = sum(item.amount or 0 for item in splits)
            if total != values.get("amount"):
                raise ValueError("amount 分帳金額總和必須等於交易總額")
        return values

class TransactionSplitResponse(BaseModel):
    id: str
    transaction_id: str
    user_id: str
    amount: Decimal
    percentage: Optional[Decimal] = None

    class Config:
        from_attributes = True

class TransactionResponse(BaseModel):
    id: str
    group_id: str
    payer_id: str
    title: str
    description: Optional[str] = None
    amount: Decimal
    currency: str
    split_type: str
    paid_at: datetime
    created_at: datetime
    updated_at: Optional[datetime] = None
    splits: List[TransactionSplitResponse] = []

    class Config:
        from_attributes = True
