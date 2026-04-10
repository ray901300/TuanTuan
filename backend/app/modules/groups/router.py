from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.modules.auth.dependencies import get_current_user
from app.modules.auth.models import User
from app.modules.groups import schema, service
from app.common.response import ResponseModel
from app.common.exception import NotFoundException, ForbiddenException, ConflictException

router = APIRouter()

def handle_service_exception(error: Exception) -> HTTPException:
    if isinstance(error, NotFoundException):
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error))
    if isinstance(error, ForbiddenException):
        return HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(error))
    if isinstance(error, ConflictException):
        return HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(error))
    return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error))

@router.post("/", response_model=ResponseModel[schema.GroupResponse])
async def create_group(
    request: schema.GroupCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        group_service = service.GroupService(db)
        group = group_service.create_group(
            owner_id=current_user.id,
            name=request.name,
            description=request.description,
        )
        return ResponseModel(
            code=200,
            message="群組已建立",
            data=schema.GroupResponse.from_orm(group)
        )
    except Exception as e:
        raise handle_service_exception(e)

@router.get("/", response_model=ResponseModel[list[schema.GroupResponse]])
async def list_groups(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    group_service = service.GroupService(db)
    groups = group_service.list_groups_for_user(current_user.id)
    return ResponseModel(
        code=200,
        message="群組列表載入成功",
        data=[schema.GroupResponse.from_orm(group) for group in groups]
    )

@router.get("/{group_id}", response_model=ResponseModel[schema.GroupResponse])
async def get_group(
    group_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        group_service = service.GroupService(db)
        group = group_service.get_group_by_id(group_id)
        return ResponseModel(
            code=200,
            message="群組詳情載入成功",
            data=schema.GroupResponse.from_orm(group)
        )
    except Exception as e:
        raise handle_service_exception(e)

@router.put("/{group_id}", response_model=ResponseModel[schema.GroupResponse])
async def update_group(
    group_id: str,
    request: schema.GroupUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        group_service = service.GroupService(db)
        group = group_service.update_group(
            owner_id=current_user.id,
            group_id=group_id,
            name=request.name,
            description=request.description,
        )
        return ResponseModel(
            code=200,
            message="群組更新成功",
            data=schema.GroupResponse.from_orm(group)
        )
    except Exception as e:
        raise handle_service_exception(e)

@router.delete("/{group_id}", response_model=ResponseModel[schema.GroupResponse])
async def delete_group(
    group_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        group_service = service.GroupService(db)
        group = group_service.delete_group(
            owner_id=current_user.id,
            group_id=group_id
        )
        return ResponseModel(
            code=200,
            message="群組已刪除",
            data=schema.GroupResponse.from_orm(group)
        )
    except Exception as e:
        raise handle_service_exception(e)

@router.get("/{group_id}/members", response_model=ResponseModel[list[schema.GroupMemberResponse]])
async def list_group_members(
    group_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    group_service = service.GroupService(db)
    members = group_service.list_members(group_id)
    return ResponseModel(
        code=200,
        message="群組成員載入成功",
        data=[schema.GroupMemberResponse.from_orm(member) for member in members]
    )

@router.post("/{group_id}/members", response_model=ResponseModel[schema.GroupMemberResponse])
async def add_group_member(
    group_id: str,
    request: schema.AddGroupMemberRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        group_service = service.GroupService(db)
        member = group_service.add_member(
            owner_id=current_user.id,
            group_id=group_id,
            user_id=request.user_id,
            role=request.role,
        )
        return ResponseModel(
            code=200,
            message="已新增群組成員",
            data=schema.GroupMemberResponse.from_orm(member)
        )
    except Exception as e:
        raise handle_service_exception(e)

@router.patch("/{group_id}/members/{member_id}", response_model=ResponseModel[schema.GroupMemberResponse])
async def update_group_member(
    group_id: str,
    member_id: str,
    request: schema.UpdateGroupMemberRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        group_service = service.GroupService(db)
        member = group_service.update_member_role(
            owner_id=current_user.id,
            group_id=group_id,
            member_id=member_id,
            role=request.role,
        )
        return ResponseModel(
            code=200,
            message="群組成員角色已更新",
            data=schema.GroupMemberResponse.from_orm(member)
        )
    except Exception as e:
        raise handle_service_exception(e)

@router.delete("/{group_id}/members/{member_id}", response_model=ResponseModel[schema.GroupMemberResponse])
async def remove_group_member(
    group_id: str,
    member_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        group_service = service.GroupService(db)
        member = group_service.remove_member(
            owner_id=current_user.id,
            group_id=group_id,
            member_id=member_id,
        )
        return ResponseModel(
            code=200,
            message="群組成員已移除",
            data=schema.GroupMemberResponse.from_orm(member)
        )
    except Exception as e:
        raise handle_service_exception(e)
