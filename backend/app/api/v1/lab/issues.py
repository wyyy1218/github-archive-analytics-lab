"""
Lab Issue 和 PR 管理 API
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from app.db.session import get_lab_db
from app.core.dependencies import get_current_active_user
from app.models.lab.lab_models import LabUser, LabIssue, LabPullRequest, LabComment, LabLabel
from app.schemas.lab.issue import (
    LabIssueCreate, LabIssueUpdate, LabIssueOut, LabIssueDetail,
    LabPullRequestCreate, LabPullRequestUpdate, LabPullRequestOut,
    LabCommentCreate, LabCommentOut, LabLabelCreate, LabLabelOut
)
from app.crud.crud_lab_repo import crud_lab_repo

router = APIRouter()


# ========== Issue 管理 ==========

@router.post("/{owner}/{repo_name}/issues", response_model=LabIssueOut, status_code=status.HTTP_201_CREATED)
def create_issue(
    owner: str,
    repo_name: str,
    issue_in: LabIssueCreate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """创建 Issue（公开仓库所有人都可以创建）"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # 公开仓库所有人都可以创建 issue，私有仓库需要权限
    if repo.is_private and not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    # 获取下一个 issue 编号
    max_number = db.query(func.max(LabIssue.issue_number)).filter(
        LabIssue.repo_path == repo_path
    ).scalar() or 0
    
    issue = LabIssue(
        repo_path=repo_path,
        issue_number=max_number + 1,
        title=issue_in.title,
        author=current_user.username,
        status='open'
    )
    db.add(issue)
    
    # 如果有标签，创建标签关联
    if issue_in.labels:
        for label_name in issue_in.labels:
            # 检查标签是否存在，不存在则创建
            label = db.query(LabLabel).filter(
                LabLabel.repo_path == repo_path,
                LabLabel.label_name == label_name
            ).first()
            if not label:
                label = LabLabel(
                    repo_path=repo_path,
                    label_name=label_name,
                    color_code="#0366d6"
                )
                db.add(label)
    
    db.commit()
    db.refresh(issue)
    return issue


@router.get("/{owner}/{repo_name}/issues", response_model=List[LabIssueOut])
def list_issues(
    owner: str,
    repo_name: str,
    status_filter: str = None,
    skip: int = 0,
    limit: int = 100,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取仓库 Issue 列表"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    query = db.query(LabIssue).filter(LabIssue.repo_path == repo_path)
    if status_filter:
        query = query.filter(LabIssue.status == status_filter)
    
    issues = query.offset(skip).limit(limit).all()
    return issues


@router.get("/{owner}/{repo_name}/issues/{issue_number}", response_model=LabIssueDetail)
def get_issue(
    owner: str,
    repo_name: str,
    issue_number: int,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取 Issue 详情"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    issue = db.query(LabIssue).filter(
        LabIssue.repo_path == repo_path,
        LabIssue.issue_number == issue_number
    ).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    
    # 获取评论数
    comments_count = db.query(func.count(LabComment.comment_id)).filter(
        LabComment.repo_path == repo_path,
        LabComment.target_type == 'issue',
        LabComment.target_number == issue_number
    ).scalar() or 0
    
    # 获取标签（这里简化处理，实际可以通过关联表）
    labels = db.query(LabLabel.label_name).filter(
        LabLabel.repo_path == repo_path
    ).all()
    label_names = [l[0] for l in labels]
    
    return {
        **issue.__dict__,
        'comments_count': comments_count,
        'labels': label_names
    }


@router.patch("/{owner}/{repo_name}/issues/{issue_number}", response_model=LabIssueOut)
def update_issue(
    owner: str,
    repo_name: str,
    issue_number: int,
    issue_in: LabIssueUpdate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """更新 Issue（仅 author 或 repo owner 可操作）"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    issue = db.query(LabIssue).filter(
        LabIssue.repo_path == repo_path,
        LabIssue.issue_number == issue_number
    ).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")
    
    # 只有 author 或 repo owner 可以更新
    if issue.author != current_user.username and repo.owner_name != current_user.username:
        raise HTTPException(status_code=403, detail="Only issue author or repo owner can update")
    
    update_data = issue_in.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(issue, key, value)
    
    db.commit()
    db.refresh(issue)
    return issue


# ========== PR 管理 ==========

@router.post("/{owner}/{repo_name}/pulls", response_model=LabPullRequestOut, status_code=status.HTTP_201_CREATED)
def create_pull_request(
    owner: str,
    repo_name: str,
    pr_in: LabPullRequestCreate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """创建 Pull Request"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    # 获取下一个 PR 编号
    max_number = db.query(func.max(LabPullRequest.pr_number)).filter(
        LabPullRequest.repo_path == repo_path
    ).scalar() or 0
    
    pr = LabPullRequest(
        repo_path=repo_path,
        pr_number=max_number + 1,
        base_branch=pr_in.base_branch,
        head_branch=pr_in.head_branch,
        author=current_user.username,
        is_merged=False
    )
    db.add(pr)
    db.commit()
    db.refresh(pr)
    return pr


@router.get("/{owner}/{repo_name}/pulls", response_model=List[LabPullRequestOut])
def list_pull_requests(
    owner: str,
    repo_name: str,
    skip: int = 0,
    limit: int = 100,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取仓库 PR 列表"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    prs = db.query(LabPullRequest).filter(
        LabPullRequest.repo_path == repo_path
    ).offset(skip).limit(limit).all()
    return prs


@router.patch("/{owner}/{repo_name}/pulls/{pr_number}", response_model=LabPullRequestOut)
def update_pull_request(
    owner: str,
    repo_name: str,
    pr_number: int,
    pr_in: LabPullRequestUpdate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """更新 PR（仅 author 或 repo owner 可操作）"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    pr = db.query(LabPullRequest).filter(
        LabPullRequest.repo_path == repo_path,
        LabPullRequest.pr_number == pr_number
    ).first()
    if not pr:
        raise HTTPException(status_code=404, detail="Pull request not found")
    
    # 只有 author 或 repo owner 可以更新
    if pr.author != current_user.username and repo.owner_name != current_user.username:
        raise HTTPException(status_code=403, detail="Only PR author or repo owner can update")
    
    update_data = pr_in.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(pr, key, value)
    
    db.commit()
    db.refresh(pr)
    return pr


# ========== 评论管理 ==========

@router.post("/{owner}/{repo_name}/comments", response_model=LabCommentOut, status_code=status.HTTP_201_CREATED)
def create_comment(
    owner: str,
    repo_name: str,
    comment_in: LabCommentCreate,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """创建评论（针对 Issue 或 PR）"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    comment = LabComment(
        repo_path=repo_path,
        target_type=comment_in.target_type,
        target_number=comment_in.target_number,
        author=current_user.username,
        body=comment_in.body
    )
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


@router.get("/{owner}/{repo_name}/comments", response_model=List[LabCommentOut])
def list_comments(
    owner: str,
    repo_name: str,
    target_type: str,
    target_number: int,
    current_user: LabUser = Depends(get_current_active_user),
    db: Session = Depends(get_lab_db)
):
    """获取评论列表"""
    repo_path = f"{owner}/{repo_name}"
    repo = crud_lab_repo.get_repo(db, repo_path)
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if not crud_lab_repo.check_repo_access(db, repo_path, current_user.username):
        raise HTTPException(status_code=403, detail="Access denied")
    
    comments = db.query(LabComment).filter(
        LabComment.repo_path == repo_path,
        LabComment.target_type == target_type,
        LabComment.target_number == target_number
    ).all()
    return comments



