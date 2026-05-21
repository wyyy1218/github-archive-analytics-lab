"""
Lab 仓库管理 API
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_lab_db
from app.core.dependencies import get_current_active_user, require_role
from app.models.lab.lab_models import LabUser, LabRepository
from app.schemas.lab.repository import (
    LabRepositoryCreate, LabRepositoryUpdate, LabRepositoryOut, LabRepositoryDetail,
    LabBranchCreate, LabBranchOut, LabReleaseCreate, LabReleaseOut,
    LabCollaboratorAdd, LabCollaboratorOut
)
from app.crud.crud_lab_repo import crud_lab_repo
from app.models.lab.lab_models import LabBranch, LabRelease, LabCollaborator

router = APIRouter()


@router.post("/", response_model=LabRepositoryOut, status_code=status.HTTP_201_CREATED)
def create_repository(
    repo_in: LabRepositoryCreate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """创建新仓库"""
    # 检查仓库名是否已存在
    repo_path = f"{current_user.username}/{repo_in.repo_name}"
    existing = crud_lab_repo.get_repo(db, repo_path)
    if existing:
        raise HTTPException(status_code=400, detail="Repository name already exists")
    
    repo = crud_lab_repo.create_repo(
        db=db,
        owner_name=current_user.username,
        repo_name=repo_in.repo_name,
        description=repo_in.description,
        is_private=repo_in.is_private,
        default_branch=repo_in.default_branch
    )
    return repo


@router.get("/", response_model=List[LabRepositoryOut])
def list_my_repositories(
    skip: int = 0,
    limit: int = 100,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取当前用户拥有的仓库"""
    repos = crud_lab_repo.get_user_repos(db, current_user.username, skip=skip, limit=limit)
    return repos


@router.get("/public", response_model=List[LabRepositoryOut])
def list_public_repositories(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_lab_db)
):
    """获取公开仓库列表（无需登录）"""
    repos = crud_lab_repo.get_public_repos(db, skip=skip, limit=limit)
    return repos


@router.get("/{owner}/{repo_name}", response_model=LabRepositoryDetail)
def get_repository(
    owner: str,
    repo_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取仓库详情"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # 检查访问权限
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    # 获取统计信息
    stats = crud_lab_repo.get_repo_stats(db, repo_path)
    
    return {
        **repo.__dict__,
        **stats
    }


@router.patch("/{owner}/{repo_name}", response_model=LabRepositoryOut)
def update_repository(
    owner: str,
    repo_name: str,
    repo_in: LabRepositoryUpdate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """更新仓库信息（仅 owner 可操作）"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if repo.owner_name != current_user.username:
        raise HTTPException(status_code=403, detail="Only repository owner can update")
    
    update_data = repo_in.dict(exclude_unset=True)
    updated_repo = crud_lab_repo.update_repo(db, repo_path, **update_data)
    return updated_repo


@router.delete("/{owner}/{repo_name}", status_code=status.HTTP_204_NO_CONTENT)
def delete_repository(
    owner: str,
    repo_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """删除仓库（仅 owner 可操作）"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if repo.owner_name != current_user.username:
        raise HTTPException(status_code=403, detail="Only repository owner can delete")
    
    crud_lab_repo.delete_repo(db, repo_path)
    return None


# ========== 分支管理 ==========

@router.post("/{owner}/{repo_name}/branches", response_model=LabBranchOut, status_code=status.HTTP_201_CREATED)
def create_branch(
    owner: str,
    repo_name: str,
    branch_in: LabBranchCreate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """创建分支"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    # 检查分支是否已存在
    existing = db.query(LabBranch).filter(
        LabBranch.repo_path == repo_path,
        LabBranch.branch_name == branch_in.branch_name
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Branch already exists")
    
    branch = LabBranch(
        repo_path=repo_path,
        branch_name=branch_in.branch_name,
        last_commit_sha=branch_in.last_commit_sha
    )
    db.add(branch)
    db.commit()
    db.refresh(branch)
    return branch


@router.get("/{owner}/{repo_name}/branches", response_model=List[LabBranchOut])
def list_branches(
    owner: str,
    repo_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取仓库分支列表"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    branches = db.query(LabBranch).filter(LabBranch.repo_path == repo_path).all()
    return branches


# ========== 协作者管理 ==========

@router.post("/{owner}/{repo_name}/collaborators", response_model=LabCollaboratorOut, status_code=status.HTTP_201_CREATED)
def add_collaborator(
    owner: str,
    repo_name: str,
    collaborator_in: LabCollaboratorAdd,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """添加协作者（仅 owner 可操作）"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if repo.owner_name != current_user.username:
        raise HTTPException(status_code=403, detail="Only repository owner can add collaborators")
    
    # 检查用户是否存在
    from app.models.lab.lab_models import LabUser
    user = db.query(LabUser).filter(LabUser.username == collaborator_in.username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # 检查是否已经是协作者
    existing = db.query(LabCollaborator).filter(
        LabCollaborator.repo_path == repo_path,
        LabCollaborator.username == collaborator_in.username
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="User is already a collaborator")
    
    collaborator = LabCollaborator(
        repo_path=repo_path,
        username=collaborator_in.username,
        permission=collaborator_in.permission
    )
    db.add(collaborator)
    db.commit()
    db.refresh(collaborator)
    return collaborator


@router.get("/{owner}/{repo_name}/collaborators", response_model=List[LabCollaboratorOut])
def list_collaborators(
    owner: str,
    repo_name: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取仓库协作者列表"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    collaborators = db.query(LabCollaborator).filter(
        LabCollaborator.repo_path == repo_path
    ).all()
    return collaborators


@router.delete("/{owner}/{repo_name}/collaborators/{username}", status_code=status.HTTP_204_NO_CONTENT)
def remove_collaborator(
    owner: str,
    repo_name: str,
    username: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """移除协作者（仅 owner 可操作）"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if repo.owner_name != current_user.username:
        raise HTTPException(status_code=403, detail="Only repository owner can remove collaborators")
    
    collaborator = db.query(LabCollaborator).filter(
        LabCollaborator.repo_path == repo_path,
        LabCollaborator.username == username
    ).first()
    
    if not collaborator:
        raise HTTPException(status_code=404, detail="Collaborator not found")
    
    db.delete(collaborator)
    db.commit()
    return None

