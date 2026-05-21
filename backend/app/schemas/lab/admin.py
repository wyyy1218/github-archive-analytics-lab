"""
Lab 管理员功能相关的 Pydantic Schemas
"""
from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime


class SystemStats(BaseModel):
    """系统全局统计"""
    total_users: int = 0
    total_repos: int = 0
    total_commits: int = 0
    total_issues: int = 0
    total_prs: int = 0
    total_orgs: int = 0
    active_users_today: int = 0


class UserDetail(BaseModel):
    """用户详细信息（包含隐私信息）"""
    id: int
    username: str
    email: str
    bio: Optional[str]
    user_type: str
    role: str
    created_at: datetime
    owned_repos: int = 0
    total_commits: int = 0
    created_issues: int = 0
    created_prs: int = 0


class OrgDetail(BaseModel):
    """组织详细信息（包含隐私信息）"""
    org_name: str
    owner_user: str
    description: Optional[str]
    billing_email: Optional[str]
    members_count: int = 0
    teams_count: int = 0
    repos_count: int = 0


class AuditLogOut(BaseModel):
    """审计日志输出"""
    log_id: int
    operator: str
    action: str
    target: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class SecurityInfo(BaseModel):
    """安全信息"""
    total_ssh_keys: int = 0
    total_repo_secrets: int = 0
    total_webhooks: int = 0
    recent_audit_logs: List[AuditLogOut] = []



