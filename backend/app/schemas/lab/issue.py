"""
Lab Issue 和 PR 相关的 Pydantic Schemas
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class LabIssueCreate(BaseModel):
    """创建 Issue 的请求体"""
    title: str = Field(..., min_length=1, max_length=255)
    body: Optional[str] = None
    labels: Optional[List[str]] = Field(None, description="标签列表")


class LabIssueUpdate(BaseModel):
    """更新 Issue 的请求体"""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    body: Optional[str] = None
    status: Optional[str] = Field(None, description="状态: open, closed")


class LabIssueOut(BaseModel):
    """Issue 信息输出"""
    repo_path: str
    issue_number: int
    title: str
    author: Optional[str]
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class LabIssueDetail(LabIssueOut):
    """Issue 详细信息（包含评论）"""
    comments_count: int = 0
    labels: List[str] = []


class LabPullRequestCreate(BaseModel):
    """创建 PR 的请求体"""
    title: str = Field(..., min_length=1, max_length=255)
    body: Optional[str] = None
    base_branch: str = Field(..., description="目标分支")
    head_branch: str = Field(..., description="源分支")


class LabPullRequestUpdate(BaseModel):
    """更新 PR 的请求体"""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    body: Optional[str] = None
    is_merged: Optional[bool] = None


class LabPullRequestOut(BaseModel):
    """PR 信息输出"""
    repo_path: str
    pr_number: int
    base_branch: str
    head_branch: str
    author: Optional[str]
    is_merged: bool
    
    class Config:
        from_attributes = True


class LabCommentCreate(BaseModel):
    """创建评论的请求体"""
    body: str = Field(..., min_length=1, description="评论内容")
    target_type: str = Field(..., description="目标类型: issue 或 pr")
    target_number: int = Field(..., description="目标编号（issue_number 或 pr_number）")


class LabCommentOut(BaseModel):
    """评论信息输出"""
    comment_id: int
    repo_path: str
    target_type: str
    target_number: int
    author: Optional[str]
    body: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class LabLabelCreate(BaseModel):
    """创建标签的请求体"""
    label_name: str = Field(..., min_length=1, max_length=50)
    color_code: str = Field("#0366d6", description="颜色代码，如 #0366d6")


class LabLabelOut(BaseModel):
    """标签信息输出"""
    repo_path: str
    label_name: str
    color_code: str
    
    class Config:
        from_attributes = True



