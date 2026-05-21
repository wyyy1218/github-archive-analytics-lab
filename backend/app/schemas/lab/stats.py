"""
Lab 统计和关联数据相关的 Pydantic Schemas
"""
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class UserContributionStats(BaseModel):
    """用户贡献统计"""
    username: str
    owned_repos: int = 0
    total_commits: int = 0
    created_issues: int = 0
    created_prs: int = 0
    starred_repos: int = 0
    followers_count: int = 0
    following_count: int = 0
    collaborators_count: int = 0  # 作为协作者的仓库数


class RepoContributorStats(BaseModel):
    """仓库贡献者统计"""
    username: str
    commits_count: int = 0
    issues_count: int = 0
    prs_count: int = 0
    comments_count: int = 0
    total_contributions: int = 0


class RepoActivityItem(BaseModel):
    """仓库活动项"""
    activity_type: str  # 'commit', 'issue', 'pr', 'comment'
    activity_id: Optional[int] = None
    author: Optional[str] = None
    title: Optional[str] = None
    message: Optional[str] = None
    created_at: datetime
    repo_path: str


class RepoStatsDetail(BaseModel):
    """仓库详细统计"""
    repo_path: str
    owner_name: str
    description: Optional[str]
    is_private: bool
    star_count: int = 0
    total_issues: int = 0
    open_issues: int = 0
    total_prs: int = 0
    open_prs: int = 0
    commit_count: int = 0
    collaborators_count: int = 0
    branches_count: int = 0
    releases_count: int = 0


class UserRepoStats(BaseModel):
    """用户仓库统计（带详细信息）"""
    repo_path: str
    description: Optional[str]
    is_private: bool
    star_count: int = 0
    total_issues: int = 0
    open_issues: int = 0
    total_prs: int = 0
    open_prs: int = 0
    commit_count: int = 0
    collaborators_count: int = 0


class OrgMemberStats(BaseModel):
    """组织成员统计"""
    username: str
    role: str
    repos_count: int = 0
    commits_count: int = 0
    issues_count: int = 0
    prs_count: int = 0
    total_contributions: int = 0


class OrgRepoOverview(BaseModel):
    """组织仓库总览"""
    repo_path: str
    owner_name: str
    description: Optional[str]
    is_private: bool
    star_count: int = 0
    issues_count: int = 0
    commit_count: int = 0



