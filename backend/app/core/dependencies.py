"""
权限验证依赖函数
用于保护需要登录的 API 端点
"""
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_lab_db
from app.models.lab.lab_models import LabUser
from app.api.v1.lab.auth import get_current_user
from typing import Callable


def get_current_active_user(
    current_username: str = Depends(get_current_user),
    db: Session = Depends(get_lab_db)
):
    """获取当前活跃用户对象"""
    user = db.query(LabUser).filter(LabUser.username == current_username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


def require_role(allowed_roles: list[str]):
    """角色权限验证装饰器（作为依赖）"""
    def role_checker(current_user: LabUser = Depends(get_current_active_user)):
        # 正确处理枚举值：UserRole.ADMIN.value 是 "admin"
        if hasattr(current_user.role, 'value'):
            user_role = current_user.role.value.lower()
        elif hasattr(current_user.role, 'name'):
            # 如果是枚举对象但没有 value 属性，尝试使用 name
            role_name = current_user.role.name.lower()
            if role_name == 'org':
                user_role = 'organization'
            elif role_name == 'admin':
                user_role = 'admin'
            elif role_name == 'user':
                user_role = 'user'
            else:
                user_role = role_name
        else:
            user_role = str(current_user.role).lower()
        
        # 兼容处理：如果 role 是 "org"，也认为是 organization
        if user_role == 'org':
            user_role = 'organization'
        
        # 调试信息
        print(f"DEBUG require_role: User {current_user.username}, role type: {type(current_user.role)}, role value: {user_role}, allowed: {allowed_roles}")
        
        if user_role not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail=f"Access denied. Required roles: {', '.join(allowed_roles)}, but current role is: {user_role}"
            )
        return current_user
    return role_checker


def get_user_or_org_repos(
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取用户或组织拥有的仓库列表（用于权限检查）"""
    from app.models.lab.lab_models import LabRepository, LabOrgMember
    
    # 用户拥有的仓库
    user_repos = db.query(LabRepository).filter(
        LabRepository.owner_name == current_user.username
    ).all()
    
    # 如果是组织成员，获取组织仓库
    org_repos = []
    if current_user.user_type == 'organization':
        # 如果是组织账号，查找该组织成员拥有的仓库
        org_members = db.query(LabOrgMember).filter(
            LabOrgMember.org_name == current_user.username
        ).all()
        member_usernames = [m.username for m in org_members]
        if member_usernames:
            org_repos = db.query(LabRepository).filter(
                LabRepository.owner_name.in_(member_usernames)
            ).all()
    
    return {
        'user': current_user,
        'owned_repos': [r.repo_path for r in user_repos],
        'org_repos': [r.repo_path for r in org_repos] if org_repos else []
    }

