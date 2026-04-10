import uuid
from sqlalchemy import Column, String, Numeric, DateTime, Boolean, ForeignKey, func
from sqlalchemy.orm import relationship
from app.database import Base

class Settlement(Base):
    """結算記錄"""
    __tablename__ = "settlements"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    group_id = Column(String(36), ForeignKey("groups.id"), nullable=False, index=True)
    total_amount = Column(Numeric(12, 2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    is_active = Column(Boolean, default=True, index=True)

    transfers = relationship("SettlementTransfer", back_populates="settlement", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Settlement group={self.group_id} total={self.total_amount}>"

class SettlementTransfer(Base):
    """結算轉帳明細"""
    __tablename__ = "settlement_transfers"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    settlement_id = Column(String(36), ForeignKey("settlements.id"), nullable=False, index=True)
    from_user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    to_user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    amount = Column(Numeric(12, 2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    settlement = relationship("Settlement", back_populates="transfers")

    def __repr__(self):
        return f"<SettlementTransfer from={self.from_user_id} to={self.to_user_id} amount={self.amount}>"
