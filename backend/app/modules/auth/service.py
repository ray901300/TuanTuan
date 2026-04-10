from sqlalchemy.orm import Session
from app.modules.auth.models import User
from app.common.security import hash_password, verify_password
from app.common.exception import ConflictException, UnauthorizedException

class AuthService:
    """認證服務"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def register(self, username: str, email: str, password: str, display_name: str = None) -> User:
        """用戶註冊"""
        # 檢查用戶名是否已存在
        existing_user = self.db.query(User).filter(
            (User.username == username) | (User.email == email)
        ).first()
        
        if existing_user:
            raise ConflictException("用戶名或郵箱已存在")
        
        # 創建新用戶
        user = User(
            username=username,
            email=email,
            password_hash=hash_password(password),
            display_name=display_name or username
        )
        
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        
        return user
    
    def authenticate_user(self, username: str, password: str) -> User:
        """用戶認證"""
        user = self.db.query(User).filter(User.username == username).first()
        
        if not user or not verify_password(password, user.password_hash):
            raise UnauthorizedException("用戶名或密碼錯誤")
        
        if not user.is_active:
            raise UnauthorizedException("用戶已被停用")
        
        return user
    
    def get_user_by_id(self, user_id: str) -> User:
        """根據 ID 獲取用戶"""
        user = self.db.query(User).filter(User.id == user_id).first()
        
        if not user:
            raise UnauthorizedException("用戶不存在")
        
        return user
    
    def get_user_by_username(self, username: str) -> User:
        """根據用戶名獲取用戶"""
        return self.db.query(User).filter(User.username == username).first()
