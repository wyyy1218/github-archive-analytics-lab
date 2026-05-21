"""
Lab 仓库相关的 Pydantic Schemas
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class LabRepositoryCreate(BaseModel):
    """创建仓库的请求体"""
    repo_name: str = Field(..., min_length=1, max_length=100, description="仓库名称")
    description: Optional[str] = Field(None, max_length=500, description="仓库描述")
    is_private: bool = Field(False, description="是否为私有仓库")
    default_branch: str = Field("main", description="默认分支名")


class LabRepositoryUpdate(BaseModel):
    """更新仓库的请求体"""
    description: Optional[str] = Field(None, max_length=500)
    is_private: Optional[bool] = None
    default_branch: Optional[str] = None


class LabRepositoryOut(BaseModel):
    """仓库信息输出"""
    repo_path: str
    owner_name: str
    description: Optional[str]
    is_private: bool
    default_branch: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class LabRepositoryDetail(LabRepositoryOut):
    """仓库详细信息（包含统计）"""
    star_count: int = 0
    open_issues_count: int = 0
    open_prs_count: int = 0
    branches_count: int = 0
    collaborators_count: int = 0


class LabBranchCreate(BaseModel):
    """创建分支的请求体"""
    branch_name: str = Field(..., min_length=1, max_length=100)
    last_commit_sha: Optional[str] = Field(None, max_length=40)


class LabBranchOut(BaseModel):
    """分支信息输出"""
    repo_path: str
    branch_name: str
    last_commit_sha: Optional[str]
    
    class Config:
        from_attributes = True


class LabReleaseCreate(BaseModel):
    """创建发布的请求体"""
    tag_name: str = Field(..., min_length=1, max_length=50)
    release_title: str = Field(..., min_length=1, max_length=255)
    body: Optional[str] = None


class LabReleaseOut(BaseModel):
    """发布信息输出"""
    repo_path: str
    tag_name: str
    release_title: str
    body: Optional[str]
    
    class Config:
        from_attributes = True


class LabCollaboratorAdd(BaseModel):
    """添加协作者的请求体"""
    username: str = Field(..., min_length=1, max_length=100)
    permission: str = Field("read", description="权限: read, write, admin")


class LabCollaboratorOut(BaseModel):
    """协作者信息输出"""
    repo_path: str
    username: str
    permission: str
    
    class Config:
        from_attributes = True



