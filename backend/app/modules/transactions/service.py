from decimal import Decimal
from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.modules.transactions.models import Transaction, TransactionSplit
from app.modules.groups.models import Group, GroupMember
from app.common.exception import NotFoundException, ForbiddenException, ValidationException

class TransactionService:
    """交易服務"""

    def __init__(self, db: Session):
        self.db = db

    def create_transaction(
        self,
        group_id: str,
        payer_id: str,
        title: str,
        amount: Decimal,
        currency: str,
        split_type: str,
        participants: list[str],
        splits: list[dict] | None = None,
        description: str | None = None,
    ) -> Transaction:
        group = self.db.query(Group).filter(Group.id == group_id, Group.is_active == True).first()
        if not group:
            raise NotFoundException("群組未找到")

        member_ids = [member.user_id for member in group.members if member.is_active]
        if payer_id not in member_ids:
            raise ForbiddenException("付款人必須是群組成員")

        if not all(user_id in member_ids for user_id in participants):
            raise ValidationException("所有參與者必須是群組成員")

        transaction = Transaction(
            group_id=group_id,
            payer_id=payer_id,
            title=title,
            description=description,
            amount=amount,
            currency=currency,
            split_type=split_type,
        )

        split_items = self._calculate_splits(amount, split_type, participants, splits)
        for item in split_items:
            transaction.splits.append(TransactionSplit(
                user_id=item["user_id"],
                amount=item["amount"],
                percentage=item.get("percentage"),
            ))

        self.db.add(transaction)
        self.db.commit()
        self.db.refresh(transaction)
        return transaction

    def _calculate_splits(
        self,
        amount: Decimal,
        split_type: str,
        participants: list[str],
        splits: list[dict] | None = None,
    ) -> list[dict]:
        if split_type == "equal":
            per_person = (amount / len(participants)).quantize(Decimal("0.01"))
            remainder = amount - per_person * len(participants)
            result = []
            for index, user_id in enumerate(participants):
                share = per_person + (remainder if index == 0 else Decimal("0.00"))
                result.append({"user_id": user_id, "amount": share, "percentage": None})
            return result

        if not splits:
            raise ValidationException("splits 配置缺失")

        if split_type == "percentage":
            result = []
            for item in splits:
                amount_share = (amount * item["percentage"] / Decimal("100.00")).quantize(Decimal("0.01"))
                result.append({"user_id": item["user_id"], "amount": amount_share, "percentage": item["percentage"]})
            total = sum(item["amount"] for item in result)
            remainder = amount - total
            if remainder != Decimal("0.00"):
                result[0]["amount"] += remainder
            return result

        if split_type in ("amount", "custom"):
            result = []
            for item in splits:
                if item["amount"] is None:
                    raise ValidationException("amount 分帳類型需要提供每人金額")
                result.append({"user_id": item["user_id"], "amount": Decimal(item["amount"]), "percentage": item.get("percentage")})
            return result

        raise ValidationException("不支援的分帳類型")

    def get_transaction(self, transaction_id: str) -> Transaction:
        transaction = self.db.query(Transaction).filter(Transaction.id == transaction_id, Transaction.is_active == True).first()
        if not transaction:
            raise NotFoundException("交易未找到")
        return transaction

    def list_transactions_by_group(self, group_id: str) -> list[Transaction]:
        group = self.db.query(Group).filter(Group.id == group_id, Group.is_active == True).first()
        if not group:
            raise NotFoundException("群組未找到")
        return self.db.query(Transaction).filter(Transaction.group_id == group_id, Transaction.is_active == True).all()
