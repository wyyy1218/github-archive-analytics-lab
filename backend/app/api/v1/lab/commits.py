"""
Lab 提交记录和文件管理 API
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
import hashlib
from datetime import datetime
from app.db.session import get_lab_db
from app.core.dependencies import get_current_active_user
from app.models.lab.lab_models import LabUser, LabCommit, LabFileChange
from app.schemas.lab.commit import (
    LabCommitWithFiles, LabCommitOut, LabCommitDetail,
    LabFileChangeOut
)
from app.crud.crud_lab_repo import crud_lab_repo

router = APIRouter()


def generate_commit_sha(repo_path: str, branch_name: str, message: str, author: str, timestamp: datetime) -> str:
    """生成提交 SHA（简化版：基于内容生成）"""
    content = f"{repo_path}{branch_name}{message}{author}{timestamp.isoformat()}"
    return hashlib.sha1(content.encode()).hexdigest()


@router.post("/{owner}/{repo_name}/commits", response_model=LabCommitOut, status_code=status.HTTP_201_CREATED)
def create_commit(
    owner: str,
    repo_name: str,
    commit_in: LabCommitWithFiles,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """创建提交（上传代码）"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # 检查权限：只有 owner 或 collaborator 可以提交
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    # 检查分支是否存在
    from app.models.lab.lab_models import LabBranch
    branch = db.query(LabBranch).filter(
        LabBranch.repo_path == repo_path,
        LabBranch.branch_name == commit_in.branch_name
    ).first()
    if not branch:
        raise HTTPException(status_code=404, detail="Branch not found")
    
    # 生成提交 SHA
    timestamp = datetime.utcnow()
    commit_sha = generate_commit_sha(repo_path, commit_in.branch_name, commit_in.message, current_user.username, timestamp)
    
    # 创建提交记录
    commit = LabCommit(
        repo_path=repo_path,
        branch_name=commit_in.branch_name,
        commit_sha=commit_sha,
        author=current_user.username,
        message=commit_in.message,
        parent_sha=commit_in.parent_sha or branch.last_commit_sha,
        created_at=timestamp
    )
    db.add(commit)
    db.flush()  # 先 flush 获取 commit_id
    
    # 创建文件变更记录
    for file_change in commit_in.files:
        file_change_obj = LabFileChange(
            commit_id=commit.commit_id,
            file_path=file_change.file_path,
            change_type=file_change.change_type,
            file_content=file_change.file_content if file_change.change_type != 'deleted' else None
        )
        db.add(file_change_obj)
    
    # 更新分支的 last_commit_sha
    branch.last_commit_sha = commit_sha
    
    db.commit()
    db.refresh(commit)
    return commit


@router.get("/{owner}/{repo_name}/commits", response_model=List[LabCommitOut])
def list_commits(
    owner: str,
    repo_name: str,
    branch_name: str = None,
    skip: int = 0,
    limit: int = 100,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取提交列表"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    query = db.query(LabCommit).filter(LabCommit.repo_path == repo_path)
    if branch_name:
        query = query.filter(LabCommit.branch_name == branch_name)
    
    commits = query.order_by(LabCommit.created_at.desc()).offset(skip).limit(limit).all()
    return commits


@router.get("/{owner}/{repo_name}/commits/{commit_sha}", response_model=LabCommitDetail)
def get_commit_detail(
    owner: str,
    repo_name: str,
    commit_sha: str,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取提交详情（包含文件变更）"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    commit = db.query(LabCommit).filter(
        LabCommit.repo_path == repo_path,
        LabCommit.commit_sha == commit_sha
    ).first()
    if not commit:
        raise HTTPException(status_code=404, detail="Commit not found")
    
    # 获取文件变更
    file_changes = db.query(LabFileChange).filter(
        LabFileChange.commit_id == commit.commit_id
    ).all()
    
    return {
        **commit.__dict__,
        'files': file_changes
    }



