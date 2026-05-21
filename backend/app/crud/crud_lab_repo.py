"""
Lab 仓库相关的 CRUD 操作
"""
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.lab.lab_models import (
    LabRepository, LabBranch, LabRelease, LabCollaborator,
    LabStar, LabIssue, LabPullRequest
)
from typing import List, Optional, Dict


class CRUDLabRepository:
    """仓库 CRUD 操作"""
    
    @staticmethod
    def create_repo(db: Session, owner_name: str, repo_name: str, description: Optional[str] = None, 
                   is_private: bool = False, default_branch: str = "main") -> LabRepository:
        """创建仓库"""
        repo_path = f"{owner_name}/{repo_name}"
        repo = LabRepository(
            repo_path=repo_path,
            owner_name=owner_name,
            description=description,
            is_private=is_private,
            default_branch=default_branch
        )
        db.add(repo)
        # 关键修复：先 flush 确保仓库先插入数据库，满足外键约束
        db.flush()
        
        # 自动创建默认分支（此时仓库已存在于数据库中）
        default_branch_obj = LabBranch(
            repo_path=repo_path,
            branch_name=default_branch,
            last_commit_sha=None
        )
        db.add(default_branch_obj)
        db.commit()
        db.refresh(repo)
        return repo
    
    @staticmethod
    def get_repo(db: Session, repo_path: str) -> Optional[LabRepository]:
        """获取仓库"""
        return db.query(LabRepository).filter(LabRepository.repo_path == repo_path).first()
    
    @staticmethod
    def get_user_repos(db: Session, username: str, skip: int = 0, limit: int = 100) -> List[LabRepository]:
        """获取用户拥有的仓库"""
        return db.query(LabRepository).filter(
            LabRepository.owner_name == username
        ).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_public_repos(db: Session, skip: int = 0, limit: int = 100) -> List[LabRepository]:
        """获取公开仓库"""
        return db.query(LabRepository).filter(
            LabRepository.is_private == False
        ).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_repo(db: Session, repo_path: str, **kwargs) -> Optional[LabRepository]:
        """更新仓库"""
        repo = db.query(LabRepository).filter(LabRepository.repo_path == repo_path).first()
        if not repo:
            return None
        for key, value in kwargs.items():
            if value is not None:
                setattr(repo, key, value)
        db.commit()
        db.refresh(repo)
        return repo
    
    @staticmethod
    def delete_repo(db: Session, repo_path: str) -> bool:
        """删除仓库（级联删除相关数据）"""
        repo = db.query(LabRepository).filter(LabRepository.repo_path == repo_path).first()
        if not repo:
            return False
        db.delete(repo)
        db.commit()
        return True
    
    @staticmethod
    def get_repo_stats(db: Session, repo_path: str) -> Dict[str, int]:
        """获取仓库统计信息"""
        star_count = db.query(func.count(LabStar.repo_path)).filter(
            LabStar.repo_path == repo_path
        ).scalar() or 0
        
        open_issues_count = db.query(func.count(LabIssue.issue_number)).filter(
            LabIssue.repo_path == repo_path,
            LabIssue.status == 'open'
        ).scalar() or 0
        
        open_prs_count = db.query(func.count(LabPullRequest.pr_number)).filter(
            LabPullRequest.repo_path == repo_path,
            LabPullRequest.is_merged == False
        ).scalar() or 0
        
        branches_count = db.query(func.count(LabBranch.branch_name)).filter(
            LabBranch.repo_path == repo_path
        ).scalar() or 0
        
        collaborators_count = db.query(func.count(LabCollaborator.username)).filter(
            LabCollaborator.repo_path == repo_path
        ).scalar() or 0
        
        return {
            'star_count': star_count,
            'open_issues_count': open_issues_count,
            'open_prs_count': open_prs_count,
            'branches_count': branches_count,
            'collaborators_count': collaborators_count
        }
    
    @staticmethod
    def check_repo_access(db: Session, repo_path: str, username: str) -> bool:
        """检查用户是否有权限访问仓库"""
        repo = db.query(LabRepository).filter(LabRepository.repo_path == repo_path).first()
        if not repo:
            return False
        
        # 公开仓库所有人都可以访问
        if not repo.is_private:
            return True
        
        # 私有仓库：只有 owner 或 collaborator 可以访问
        if repo.owner_name == username:
            return True
        
        collaborator = db.query(LabCollaborator).filter(
            LabCollaborator.repo_path == repo_path,
            LabCollaborator.username == username
        ).first()
        return collaborator is not None


crud_lab_repo = CRUDLabRepository()

