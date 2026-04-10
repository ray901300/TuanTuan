from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.modules.auth.dependencies import get_current_user
from app.modules.auth.models import User
from app.modules.settlements import schema, service
from app.common.response import ResponseModel
from app.common.exception import NotFoundException

router = APIRouter()

@router.get("/group/{group_id}", response_model=ResponseModel[schema.SettlementResponse])
async def get_group_settlement(
    group_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        settlement_service = service.SettlementService(db)
        settlement = settlement_service.calculate_settlements(group_id)
        return ResponseModel(
            code=200,
            message="結算結果已計算",
            data=schema.SettlementResponse(**settlement)
        )
    except NotFoundException as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
