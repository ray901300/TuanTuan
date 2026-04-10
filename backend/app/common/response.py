from pydantic import BaseModel
from typing import TypeVar, Generic, Optional, List
from datetime import datetime

T = TypeVar('T')

class ResponseModel(BaseModel, Generic[T]):
    """統一響應格式"""
    code: int
    message: str
    data: Optional[T] = None
    timestamp: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "code": 200,
                "message": "success",
                "data": {},
                "timestamp": "2026-04-10T10:30:00Z"
            }
        }

class PaginatedResponse(BaseModel, Generic[T]):
    """分頁響應"""
    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int
    
    class Config:
        json_schema_extra = {
            "example": {
                "items": [],
                "total": 100,
                "page": 1,
                "page_size": 20,
                "total_pages": 5
            }
        }

class ErrorResponse(BaseModel):
    """錯誤響應"""
    code: int
    message: str
    errors: Optional[List[dict]] = None
    timestamp: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "code": 400,
                "message": "Invalid input",
                "errors": [
                    {
                        "field": "email",
                        "message": "Invalid email format"
                    }
                ],
                "timestamp": "2026-04-10T10:30:00Z"
            }
        }
