"""
Lab 管理员功能 API
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from datetime import datetime, timedelta
from app.db.session import get_lab_db
from app.core.dependencies import get_current_active_user, require_role
from app.models.lab.lab_models import (
    LabUser, LabRepository, LabCommit, LabIssue, LabPullRequest,
    LabOrganization, LabOrgMember, LabTeam, LabSSHKey, LabRepoSecret, LabWebhook, LabAuditLog
)
from app.schemas.lab.admin import (
    SystemStats, UserDetail, OrgDetail, AuditLogOut, SecurityInfo
)
from app.schemas.lab.stats import UserContributionStats
from app.crud.crud_lab_stats import crud_lab_stats

router = APIRouter()


# ========== 系统全局统计 ==========

@router.get("/system/stats", response_model=SystemStats)
def get_system_stats(
    current_user: LabUser = Depends(require_role(['admin'])),
    db: Session = Depends(get_lab_db)
):
    """获取系统全局统计（仅 admin）"""
    # 总用户数
    total_users = db.query(func.count(LabUser.id)).scalar() or 0
    
    # 总仓库数
    total_repos = db.query(func.count(LabRepository.repo_path)).scalar() or 0
    
    # 总提交数（如果表存在）
    try:
        total_commits = db.query(func.count(LabCommit.commit_id)).scalar() or 0
    except Exception:
        total_commits = 0
    
    # 总 Issues 数
    total_issues = db.query(func.count(LabIssue.issue_number)).scalar() or 0
    
    # 总 PRs 数
    total_prs = db.query(func.count(LabPullRequest.pr_number)).scalar() or 0
    
    # 总组织数
    total_orgs = db.query(func.count(LabOrganization.org_name)).scalar() or 0
    
    # 今日活跃用户（简化版：最近24小时有活动的用户）
    try:
        yesterday = datetime.utcnow() - timedelta(days=1)
        active_users_today = db.query(func.count(func.distinct(LabCommit.author))).filter(
            LabCommit.created_at >= yesterday
        ).scalar() or 0
    except Exception:
        active_users_today = 0
    
    return SystemStats(
        total_users=total_users,
        total_repos=total_repos,
        total_commits=total_commits,
        total_issues=total_issues,
        total_prs=total_prs,
        total_orgs=total_orgs,
        active_users_today=active_users_today
    )


# ========== 用户管理 ==========

@router.get("/users", response_model=List[UserDetail])
def list_all_users(
    skip: int = 0,
    limit: int = 100,
    current_user: LabUser = Depends(require_role(['admin'])),
    db: Session = Depends(get_lab_db)
):
    """获取所有用户列表（仅 admin，包含隐私信息）"""
    # 使用原始 SQL 查询避免枚举转换问题
    from sqlalchemy import text
    query = text("""
        SELECT id, username, email, bio, user_type, role, created_at
        FROM lab_users
        LIMIT :limit OFFSET :offset
    """)
    raw_users = db.execute(query, {"limit": limit, "offset": skip}).fetchall()
    
    result = []
    for row in raw_users:
        user_id, username, email, bio, user_type, role_str, created_at = row
        
        # 获取用户统计
        stats = crud_lab_stats.get_user_contribution_stats(db, username)
        
        # 转换 role 字符串为小写
        if role_str:
            role_lower = role_str.lower()
            # 兼容处理：ADMIN -> admin, ORG -> organization, USER -> user
            if role_lower == 'admin':
                role_lower = 'admin'
            elif role_lower in ['org', 'organization']:
                role_lower = 'organization'
            elif role_lower == 'user':
                role_lower = 'user'
        else:
            role_lower = 'user'
        
        result.append(UserDetail(
            id=user_id,
            username=username,
            email=email or '',  # 隐私信息
            bio=bio,
            user_type=user_type or 'individual',
            role=role_lower,
            created_at=created_at,
            owned_repos=stats.owned_repos,
            total_commits=stats.total_commits,
            created_issues=stats.created_issues,
            created_prs=stats.created_prs
        ))
    
    return result


@router.get("/users/{username}/detail", response_model=UserDetail)
def get_user_detail(
    username: str,
    current_user: LabUser = Depends(require_role(['admin'])),
    db: Session = Depends(get_lab_db)
):
    """获取用户详细信息（仅 admin，包含隐私信息）"""
    user = db.query(LabUser).filter(LabUser.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # 获取用户统计
    stats = crud_lab_stats.get_user_contribution_stats(db, username)
    
    return UserDetail(
        id=user.id,
        username=user.username,
        email=user.email,  # 隐私信息
        bio=user.bio,
        user_type=user.user_type,
        role=str(user.role).lower() if hasattr(user.role, 'value') else str(user.role).lower(),
        created_at=user.created_at,
        owned_repos=stats.owned_repos,
        total_commits=stats.total_commits,
        created_issues=stats.created_issues,
        created_prs=stats.created_prs
    )


# ========== 组织管理 ==========

@router.get("/organizations", response_model=List[OrgDetail])
def list_all_organizations(
    current_user: LabUser = Depends(require_role(['admin'])),
    db: Session = Depends(get_lab_db)
):
    """获取所有组织列表（仅 admin，包含隐私信息）"""
    orgs = db.query(LabOrganization).all()
    
    result = []
    for org in orgs:
        # 获取成员数
        members_count = db.query(func.count(LabOrgMember.username)).filter(
            LabOrgMember.org_name == org.org_name
        ).scalar() or 0
        
        # 获取团队数
        teams_count = db.query(func.count(LabTeam.team_name)).filter(
            LabTeam.org_name == org.org_name
        ).scalar() or 0
        
        # 获取仓库数（组织成员拥有的仓库）
        members = db.query(LabOrgMember.username).filter(
            LabOrgMember.org_name == org.org_name
        ).all()
        member_usernames = [m[0] for m in members]
        repos_count = 0
        if member_usernames:
            repos_count = db.query(func.count(LabRepository.repo_path)).filter(
                LabRepository.owner_name.in_(member_usernames)
            ).scalar() or 0
        
        result.append(OrgDetail(
            org_name=org.org_name,
            owner_user=org.owner_user,
            description=org.description,
            billing_email=org.billing_email,  # 隐私信息
            members_count=members_count,
            teams_count=teams_count,
            repos_count=repos_count
        ))
    
    return result


# ========== 审计日志 ==========

@router.get("/audit-logs", response_model=List[AuditLogOut])
def get_audit_logs(
    skip: int = 0,
    limit: int = 100,
    current_user: LabUser = Depends(require_role(['admin'])),
    db: Session = Depends(get_lab_db)
):
    """获取审计日志（仅 admin）"""
    logs = db.query(LabAuditLog).order_by(
        LabAuditLog.created_at.desc()
    ).offset(skip).limit(limit).all()
    return logs


# ========== 安全审计 ==========

@router.get("/security/info", response_model=SecurityInfo)
def get_security_info(
    current_user: LabUser = Depends(require_role(['admin'])),
    db: Session = Depends(get_lab_db)
):
    """获取安全信息（仅 admin）"""
    # SSH 密钥总数
    total_ssh_keys = db.query(func.count(LabSSHKey.key_id)).scalar() or 0
    
    # 仓库密钥总数
    total_repo_secrets = db.query(func.count(LabRepoSecret.secret_name)).scalar() or 0
    
    # Webhooks 总数
    total_webhooks = db.query(func.count(LabWebhook.id)).scalar() or 0
    
    # 最近的审计日志
    recent_logs = db.query(LabAuditLog).order_by(
        LabAuditLog.created_at.desc()
    ).limit(10).all()
    
    return SecurityInfo(
        total_ssh_keys=total_ssh_keys,
        total_repo_secrets=total_repo_secrets,
        total_webhooks=total_webhooks,
        recent_audit_logs=recent_logs
    )

