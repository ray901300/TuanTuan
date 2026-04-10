from decimal import Decimal
from sqlalchemy.orm import Session
from app.modules.groups.models import Group
from app.modules.transactions.models import Transaction
from app.common.exception import NotFoundException

class SettlementService:
    """結算計算服務"""

    def __init__(self, db: Session):
        self.db = db

    def calculate_settlements(self, group_id: str) -> dict:
        group = self.db.query(Group).filter(Group.id == group_id, Group.is_active == True).first()
        if not group:
            raise NotFoundException("群組未找到")

        active_members = [member.user_id for member in group.members if member.is_active]
        if not active_members:
            return {"group_id": group_id, "total_amount": Decimal("0.00"), "transfers": []}

        transactions = self.db.query(Transaction).filter(
            Transaction.group_id == group_id,
            Transaction.is_active == True
        ).all()

        balances: dict[str, Decimal] = {user_id: Decimal("0.00") for user_id in active_members}

        for tx in transactions:
            payer_id = tx.payer_id
            balances[payer_id] += Decimal(tx.amount)
            total_share = Decimal("0.00")
            for split in tx.splits:
                share = Decimal(split.amount)
                total_share += share
                balances[split.user_id] -= share

            if total_share != Decimal(tx.amount):
                remainder = Decimal(tx.amount) - total_share
                balances[payer_id] -= remainder

        creditors = [(user_id, balance) for user_id, balance in balances.items() if balance > 0]
        debtors = [(user_id, balance) for user_id, balance in balances.items() if balance < 0]

        creditors.sort(key=lambda item: item[1], reverse=True)
        debtors.sort(key=lambda item: item[1])

        transfers = []
        creditor_index = 0
        debtor_index = 0

        while creditor_index < len(creditors) and debtor_index < len(debtors):
            creditor_id, creditor_amount = creditors[creditor_index]
            debtor_id, debtor_amount = debtors[debtor_index]
            payment = min(creditor_amount, -debtor_amount).quantize(Decimal("0.01"))

            transfers.append({
                "from_user_id": debtor_id,
                "to_user_id": creditor_id,
                "amount": payment,
            })

            creditor_amount -= payment
            debtor_amount += payment

            creditors[creditor_index] = (creditor_id, creditor_amount)
            debtors[debtor_index] = (debtor_id, debtor_amount)

            if creditor_amount == Decimal("0.00"):
                creditor_index += 1
            if debtor_amount == Decimal("0.00"):
                debtor_index += 1

        total_amount = sum(transfer["amount"] for transfer in transfers)

        return {
            "group_id": group_id,
            "total_amount": total_amount,
            "transfers": transfers,
        }
