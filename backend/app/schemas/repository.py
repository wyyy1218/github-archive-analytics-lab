from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# 贡献者信息
class ContributorInfo(BaseModel):
    login: str
    avatar_url: Optional[str]
    contributions: int

    class Config:
        from_attributes = True

# 仓库详情
class RepoDetailInfo(BaseModel):
    description: Optional[str]
    stargazers_count: int
    forks_count: int
    language: Optional[str]
    license_name: Optional[str]
    open_issues_count: int
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

# 最终返回给前端的完整画像
class RepoFullOut(BaseModel):
    repo_id: int
    full_name: str
    owner_login: Optional[str]
    repo_url: Optional[str]
    detail: Optional[RepoDetailInfo]
    topics: List[str] = []
    contributors: List[ContributorInfo] = []

    class Config:
        from_attributes = True

class RepoRankOut(BaseModel):
    repo_id: int
    full_name: str
    stargazers_count: int
    language: Optional[str]

    class Config:
        from_attributes = True

class RelatedRepoOut(BaseModel):
    repo_id: int
    full_name: str
    overlap_count: int  # 共同开发者的数量
    stargazers_count: int

    class Config:
        from_attributes = True