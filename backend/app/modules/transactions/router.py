from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.modules.auth.dependencies import get_current_user
from app.modules.auth.models import User
from app.modules.transactions import schema, service
from app.common.response import ResponseModel
from app.common.exception import NotFoundException, ForbiddenException, ValidationException

router = APIRouter()

def handle_service_exception(error: Exception) -> HTTPException:
    if isinstance(error, NotFoundException):
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error))
    if isinstance(error, ForbiddenException):
        return HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(error))
    if isinstance(error, ValidationException):
        return HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(error))
    return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

@router.post("/", response_model=ResponseModel[schema.TransactionResponse])
async def create_transaction(
    request: schema.TransactionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        transaction_service = service.TransactionService(db)
        transaction = transaction_service.create_transaction(
            group_id=request.group_id,
            payer_id=request.payer_id,
            title=request.title,
            amount=request.amount,
            currency=request.currency,
            split_type=request.split_type,
            participants=request.participants,
            splits=[item.dict() for item in request.splits] if request.splits else None,
            description=request.description,
        )
        return ResponseModel(
            code=200,
            message="交易已建立",
            data=schema.TransactionResponse.from_orm(transaction)
        )
    except Exception as e:
        raise handle_service_exception(e)

@router.get("/group/{group_id}", response_model=ResponseModel[list[schema.TransactionResponse]])
async def list_group_transactions(
    group_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        transaction_service = service.TransactionService(db)
        transactions = transaction_service.list_transactions_by_group(group_id)
        return ResponseModel(
            code=200,
            message="交易列表載入成功",
            data=[schema.TransactionResponse.from_orm(tx) for tx in transactions]
        )
    except Exception as e:
        raise handle_service_exception(e)

@router.get("/{transaction_id}", response_model=ResponseModel[schema.TransactionResponse])
async def get_transaction(
    transaction_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        transaction_service = service.TransactionService(db)
        transaction = transaction_service.get_transaction(transaction_id)
        return ResponseModel(
            code=200,
            message="交易明細載入成功",
            data=schema.TransactionResponse.from_orm(transaction)
        )
    except Exception as e:
        raise handle_service_exception(e)
