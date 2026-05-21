"""
Lab 提交记录相关的 Pydantic Schemas
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class LabCommitCreate(BaseModel):
    """创建提交的请求体"""
    branch_name: str = Field(..., min_length=1, max_length=100)
    message: str = Field(..., min_length=1, max_length=500, description="提交信息")
    parent_sha: Optional[str] = Field(None, max_length=40, description="父提交 SHA")


class LabFileChangeCreate(BaseModel):
    """文件变更请求体"""
    file_path: str = Field(..., min_length=1, max_length=500)
    change_type: str = Field(..., description="变更类型: added, modified, deleted")
    file_content: Optional[str] = Field(None, description="文件内容（新增或修改时必填）")


class LabCommitWithFiles(LabCommitCreate):
    """创建提交（包含文件变更）"""
    files: List[LabFileChangeCreate] = Field(..., description="文件变更列表")


class LabCommitOut(BaseModel):
    """提交信息输出"""
    commit_id: int
    repo_path: str
    branch_name: str
    commit_sha: str
    author: Optional[str]
    message: str
    created_at: datetime
    parent_sha: Optional[str]
    
    class Config:
        from_attributes = True


class LabFileChangeOut(BaseModel):
    """文件变更信息输出"""
    change_id: int
    commit_id: int
    file_path: str
    change_type: str
    file_content: Optional[str]
    
    class Config:
        from_attributes = True


class LabCommitDetail(LabCommitOut):
    """提交详细信息（包含文件变更）"""
    files: List[LabFileChangeOut] = []



