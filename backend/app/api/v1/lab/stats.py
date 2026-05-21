"""
Lab 统计和关联查询 API
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_lab_db
from app.core.dependencies import get_current_active_user
from app.models.lab.lab_models import LabUser
from app.schemas.lab.stats import (
    UserContributionStats, RepoContributorStats, RepoActivityItem,
    RepoStatsDetail, UserRepoStats, OrgMemberStats, OrgRepoOverview
)
from app.crud.crud_lab_stats import crud_lab_stats
from app.crud.crud_lab_repo import crud_lab_repo

router = APIRouter()


# ========== 用户维度统计 ==========

@router.get("/users/{username}/stats", response_model=UserContributionStats)
def get_user_contribution_stats(
    username: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取用户贡献统计（自己或 admin 可查看）"""
    # 只能查看自己的统计，除非是 admin
    user_role = str(current_user.role).lower() if hasattr(current_user.role, 'value') else str(current_user.role).lower()
    if username != current_user.username and user_role != 'admin':
        raise HTTPException(status_code=403, detail="Can only view own stats")
    
    return crud_lab_stats.get_user_contribution_stats(db, username)


@router.get("/users/{username}/repos/stats", response_model=List[UserRepoStats])
def get_user_repos_stats(
    username: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取用户所有仓库的详细统计（自己或 admin 可查看）"""
    user_role = str(current_user.role).lower() if hasattr(current_user.role, 'value') else str(current_user.role).lower()
    if username != current_user.username and user_role != 'admin':
        raise HTTPException(status_code=403, detail="Can only view own repos stats")
    
    return crud_lab_stats.get_user_repos_stats(db, username)


# ========== 仓库维度统计 ==========

@router.get("/repos/{owner}/{repo_name}/contributors", response_model=List[RepoContributorStats])
def get_repo_contributors(
    owner: str,
    repo_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取仓库贡献者统计"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # 检查访问权限
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    return crud_lab_stats.get_repo_contributors(db, repo_path)


@router.get("/repos/{owner}/{repo_name}/activity", response_model=List[RepoActivityItem])
def get_repo_activity_timeline(
    owner: str,
    repo_name: str,
    limit: int = 50,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取仓库活动时间线"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # 检查访问权限
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    return crud_lab_stats.get_repo_activity_timeline(db, repo_path, limit)


@router.get("/repos/{owner}/{repo_name}/stats", response_model=RepoStatsDetail)
def get_repo_stats_detail(
    owner: str,
    repo_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取仓库详细统计"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # 检查访问权限
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    return crud_lab_stats.get_repo_stats_detail(db, repo_path)


# ========== 组织维度统计 ==========

@router.get("/orgs/{org_name}/members/stats", response_model=List[OrgMemberStats])
def get_org_member_stats(
    org_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取组织成员统计（组织成员或 admin 可查看）"""
    from app.models.lab.lab_models import LabOrgMember
    
    user_role = str(current_user.role).lower() if hasattr(current_user.role, 'value') else str(current_user.role).lower()
    
    # 检查是否是组织成员或 admin
    if user_role != 'admin':
        is_member = db.query(LabOrgMember).filter(
            LabOrgMember.org_name == org_name,
            LabOrgMember.username == current_user.username
        ).first()
        if not is_member:
            raise HTTPException(status_code=403, detail="Not a member of this organization")
    
    return crud_lab_stats.get_org_member_stats(db, org_name)


@router.get("/orgs/{org_name}/repos/overview", response_model=List[OrgRepoOverview])
def get_org_repos_overview(
    org_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取组织仓库总览（组织成员或 admin 可查看）"""
    from app.models.lab.lab_models import LabOrgMember
    
    user_role = str(current_user.role).lower() if hasattr(current_user.role, 'value') else str(current_user.role).lower()
    
    # 检查是否是组织成员或 admin
    if user_role != 'admin':
        is_member = db.query(LabOrgMember).filter(
            LabOrgMember.org_name == org_name,
            LabOrgMember.username == current_user.username
        ).first()
        if not is_member:
            raise HTTPException(status_code=403, detail="Not a member of this organization")
    
    return crud_lab_stats.get_org_repos_overview(db, org_name)



