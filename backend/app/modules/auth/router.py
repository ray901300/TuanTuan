from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.modules.auth import schema, service
from app.common.response import ResponseModel
from app.common.security import create_access_token, create_refresh_token
from datetime import timedelta
from app.config import settings

router = APIRouter()

@router.post("/register", response_model=ResponseModel[schema.RegisterResponse])
async def register(
    request: schema.RegisterRequest,
    db: Session = Depends(get_db)
):
    """用戶註冊"""
    try:
        auth_service = service.AuthService(db)
        user = auth_service.register(
            username=request.username,
            email=request.email,
            password=request.password,
            display_name=request.display_name
        )
        
        return ResponseModel(
            code=200,
            message="註冊成功",
            data=schema.RegisterResponse.from_orm(user)
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login", response_model=ResponseModel[schema.LoginResponse])
async def login(
    request: schema.LoginRequest,
    db: Session = Depends(get_db)
):
    """用戶登錄"""
    try:
        auth_service = service.AuthService(db)
        user = auth_service.authenticate_user(request.username, request.password)
        
        access_token = create_access_token(
            data={"sub": user.id}
        )
        
        return ResponseModel(
            code=200,
            message="登錄成功",
            data=schema.LoginResponse(
                access_token=access_token,
                user=schema.UserResponse.from_orm(user)
            )
        )
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))
