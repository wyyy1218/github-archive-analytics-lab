from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# 1. 基础字段：确保这里的字段名与数据库 models 中的定义完全一致
class PullRequestBase(BaseModel):
    title: Optional[str] = None
    state: Optional[str] = None  # 'open', 'closed', 'merged'
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

# 2. 响应模型：用于 API 返回数据
class PullRequest(PullRequestBase):
    github_pr_id: int
    repo_id: int
    user_id: int

    # 核心配置：允许 Pydantic 读取 SQLAlchemy 的模型属性
    class Config:
        from_attributes = True

# 3. 增强模型：如果你想在 PR 列表里直接看到作者的名字
class PullRequestWithUser(PullRequest):
    # 假设你已经定义了简单的 UserSchema
    # author: Optional[UserBaseSchema] = None 
    pass