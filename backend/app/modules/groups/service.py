import uuid
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.modules.groups.models import Group, GroupMember
from app.modules.auth.models import User
from app.common.exception import NotFoundException, ForbiddenException, ConflictException

class GroupService:
    """群組服務"""

    def __init__(self, db: Session):
        self.db = db

    def create_group(self, owner_id: str, name: str, description: str = None) -> Group:
        """創建新群組並將建立者加入成員列表"""
        group = Group(
            id=str(uuid.uuid4()),
            name=name,
            description=description,
            owner_id=owner_id
        )

        owner_membership = GroupMember(
            id=str(uuid.uuid4()),
            group_id=group.id,
            user_id=owner_id,
            role="owner"
        )

        group.members.append(owner_membership)
        self.db.add(group)
        self.db.commit()
        self.db.refresh(group)
        return group

    def get_group_by_id(self, group_id: str) -> Group:
        """根據 ID 獲取群組"""
        group = self.db.query(Group).filter(Group.id == group_id, Group.is_active == True).first()
        if not group:
            raise NotFoundException("群組未找到")
        return group

    def list_groups_for_user(self, user_id: str) -> list[Group]:
        """獲取用戶所在的所有群組"""
        return (
            self.db
            .query(Group)
            .join(GroupMember, Group.id == GroupMember.group_id)
            .filter(GroupMember.user_id == user_id, Group.is_active == True, GroupMember.is_active == True)
            .all()
        )

    def update_group(self, owner_id: str, group_id: str, name: str = None, description: str = None) -> Group:
        """更新群組信息"""
        group = self.get_group_by_id(group_id)
        if group.owner_id != owner_id:
            raise ForbiddenException("只有群主管理員才能更新群組")

        if name:
            group.name = name
        if description is not None:
            group.description = description

        self.db.commit()
        self.db.refresh(group)
        return group

    def delete_group(self, owner_id: str, group_id: str) -> Group:
        """標記群組為已刪除"""
        group = self.get_group_by_id(group_id)
        if group.owner_id != owner_id:
            raise ForbiddenException("只有群主管理員才能刪除群組")

        group.is_active = False
        group.deleted_at = func.now()
        self.db.commit()
        return group

    def list_members(self, group_id: str) -> list[GroupMember]:
        """列出群組成員"""
        group = self.get_group_by_id(group_id)
        return [member for member in group.members if member.is_active]

    def _resolve_user_id(self, user_id_or_username: str) -> str:
        """解析輸入值為用戶 ID，支援直接輸入 username"""
        user = self.db.query(User).filter(User.id == user_id_or_username, User.is_active == True).first()
        if user:
            return user.id

        user = self.db.query(User).filter(User.username == user_id_or_username, User.is_active == True).first()
        if user:
            return user.id

        raise NotFoundException("用戶不存在，請輸入正確的用戶 ID 或帳號")

    def add_member(self, owner_id: str, group_id: str, user_id: str, role: str = "member") -> GroupMember:
        """新增群組成員"""
        group = self.get_group_by_id(group_id)
        if group.owner_id != owner_id:
            raise ForbiddenException("只有群主管理員才能新增成員")

        resolved_user_id = self._resolve_user_id(user_id)

        existing_member = (
            self.db
            .query(GroupMember)
            .filter(GroupMember.group_id == group_id, GroupMember.user_id == resolved_user_id)
            .first()
        )

        if existing_member and existing_member.is_active:
            raise ConflictException("該用戶已經是群組成員")

        if existing_member:
            existing_member.role = role
            existing_member.is_active = True
            self.db.commit()
            self.db.refresh(existing_member)
            return existing_member

        member = GroupMember(
            id=str(uuid.uuid4()),
            group_id=group_id,
            user_id=resolved_user_id,
            role=role
        )

        self.db.add(member)
        self.db.commit()
        self.db.refresh(member)
        return member

    def remove_member(self, owner_id: str, group_id: str, member_id: str) -> GroupMember:
        """從群組中移除成員"""
        group = self.get_group_by_id(group_id)
        if group.owner_id != owner_id:
            raise ForbiddenException("只有群主管理員才能移除成員")

        member = (
            self.db
            .query(GroupMember)
            .filter(GroupMember.id == member_id, GroupMember.group_id == group_id, GroupMember.is_active == True)
            .first()
        )

        if not member:
            raise NotFoundException("群組成員未找到")

        if member.user_id == owner_id:
            raise ForbiddenException("無法移除群主自身")

        member.is_active = False
        member.deleted_at = func.now()
        self.db.commit()
        return member

    def update_member_role(self, owner_id: str, group_id: str, member_id: str, role: str) -> GroupMember:
        """更新群組成員角色"""
        group = self.get_group_by_id(group_id)
        if group.owner_id != owner_id:
            raise ForbiddenException("只有群主管理員才能更新成員角色")

        member = (
            self.db
            .query(GroupMember)
            .filter(GroupMember.id == member_id, GroupMember.group_id == group_id, GroupMember.is_active == True)
            .first()
        )

        if not member:
            raise NotFoundException("群組成員未找到")

        member.role = role
        self.db.commit()
        self.db.refresh(member)
        return member
