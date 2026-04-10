from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from app.modules.auth.schema import UserResponse

class GroupCreate(BaseModel):
    """創建群組請求"""
    name: str = Field(..., min_length=3, max_length=150)
    description: Optional[str] = Field(None, max_length=1000)

class GroupUpdate(BaseModel):
    """更新群組請求"""
    name: Optional[str] = Field(None, min_length=3, max_length=150)
    description: Optional[str] = Field(None, max_length=1000)

class GroupResponse(BaseModel):
    """群組響應"""
    id: str
    name: str
    description: Optional[str] = None
    owner_id: str
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class GroupMemberResponse(BaseModel):
    """群組成員響應"""
    id: str
    group_id: str
    user_id: str
    user: Optional[UserResponse] = None
    role: str
    is_active: bool
    joined_at: datetime

    class Config:
        from_attributes = True

class AddGroupMemberRequest(BaseModel):
    """新增群組成員請求"""
    user_id: str = Field(..., min_length=1)
    role: Optional[str] = Field("member", max_length=50)

class UpdateGroupMemberRequest(BaseModel):
    """更新群組成員角色請求"""
    role: str = Field(..., min_length=3, max_length=50)
