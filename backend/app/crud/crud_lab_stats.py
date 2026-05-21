"""
Lab 统计和关联查询相关的 CRUD 操作
"""
from sqlalchemy.orm import Session
from sqlalchemy import func, or_, and_
from app.models.lab.lab_models import (
    LabUser, LabRepository, LabCommit, LabIssue, LabPullRequest,
    LabStar, LabFollow, LabCollaborator, LabComment, LabBranch,
    LabRelease, LabOrgMember, LabOrganization
)
from app.schemas.lab.stats import (
    UserContributionStats, RepoContributorStats, RepoActivityItem,
    RepoStatsDetail, UserRepoStats, OrgMemberStats, OrgRepoOverview
)
from typing import List, Optional


class CRUDLabStats:
    """统计和关联查询 CRUD 操作"""
    
    @staticmethod
    def get_user_contribution_stats(db: Session, username: str) -> UserContributionStats:
        """获取用户贡献统计"""
        # 拥有的仓库数
        owned_repos = db.query(func.count(LabRepository.repo_path)).filter(
            LabRepository.owner_name == username
        ).scalar() or 0
        
        # 提交数（如果表不存在则返回0）
        try:
            total_commits = db.query(func.count(LabCommit.commit_id)).filter(
                LabCommit.author == username
            ).scalar() or 0
        except Exception:
            total_commits = 0
        
        # 创建的 issues 数
        created_issues = db.query(func.count(LabIssue.issue_number)).filter(
            LabIssue.author == username
        ).scalar() or 0
        
        # 创建的 PRs 数
        created_prs = db.query(func.count(LabPullRequest.pr_number)).filter(
            LabPullRequest.author == username
        ).scalar() or 0
        
        # 星标的仓库数
        starred_repos = db.query(func.count(LabStar.repo_path)).filter(
            LabStar.username == username
        ).scalar() or 0
        
        # 关注者数
        followers_count = db.query(func.count(LabFollow.follower)).filter(
            LabFollow.following == username
        ).scalar() or 0
        
        # 关注的人數
        following_count = db.query(func.count(LabFollow.following)).filter(
            LabFollow.follower == username
        ).scalar() or 0
        
        # 作为协作者的仓库数
        collaborators_count = db.query(func.count(LabCollaborator.repo_path)).filter(
            LabCollaborator.username == username
        ).scalar() or 0
        
        return UserContributionStats(
            username=username,
            owned_repos=owned_repos,
            total_commits=total_commits,
            created_issues=created_issues,
            created_prs=created_prs,
            starred_repos=starred_repos,
            followers_count=followers_count,
            following_count=following_count,
            collaborators_count=collaborators_count
        )
    
    @staticmethod
    def get_user_repos_stats(db: Session, username: str) -> List[UserRepoStats]:
        """获取用户所有仓库的详细统计"""
        repos = db.query(LabRepository).filter(
            LabRepository.owner_name == username
        ).all()
        
        result = []
        for repo in repos:
            repo_path = repo.repo_path
            
            # 星标数
            star_count = db.query(func.count(LabStar.username)).filter(
                LabStar.repo_path == repo_path
            ).scalar() or 0
            
            # Issues 统计
            total_issues = db.query(func.count(LabIssue.issue_number)).filter(
                LabIssue.repo_path == repo_path
            ).scalar() or 0
            
            open_issues = db.query(func.count(LabIssue.issue_number)).filter(
                LabIssue.repo_path == repo_path,
                LabIssue.status == 'open'
            ).scalar() or 0
            
            # PRs 统计
            total_prs = db.query(func.count(LabPullRequest.pr_number)).filter(
                LabPullRequest.repo_path == repo_path
            ).scalar() or 0
            
            open_prs = db.query(func.count(LabPullRequest.pr_number)).filter(
                LabPullRequest.repo_path == repo_path,
                LabPullRequest.is_merged == False
            ).scalar() or 0
            
            # 提交数
            commit_count = db.query(func.count(LabCommit.commit_id)).filter(
                LabCommit.repo_path == repo_path
            ).scalar() or 0
            
            # 协作者数
            collaborators_count = db.query(func.count(LabCollaborator.username)).filter(
                LabCollaborator.repo_path == repo_path
            ).scalar() or 0
            
            result.append(UserRepoStats(
                repo_path=repo_path,
                description=repo.description,
                is_private=repo.is_private,
                star_count=star_count,
                total_issues=total_issues,
                open_issues=open_issues,
                total_prs=total_prs,
                open_prs=open_prs,
                commit_count=commit_count,
                collaborators_count=collaborators_count
            ))
        
        return result
    
    @staticmethod
    def get_repo_contributors(db: Session, repo_path: str) -> List[RepoContributorStats]:
        """获取仓库贡献者统计"""
        try:
            # 获取所有有贡献的用户
            contributors_query = db.query(
                LabUser.username,
                func.count(func.distinct(LabCommit.commit_id)).label('commits'),
                func.count(func.distinct(LabIssue.issue_number)).label('issues'),
                func.count(func.distinct(LabPullRequest.pr_number)).label('prs'),
                func.count(func.distinct(LabComment.comment_id)).label('comments')
            ).outerjoin(
                LabCommit, and_(LabUser.username == LabCommit.author, LabCommit.repo_path == repo_path)
            ).outerjoin(
                LabIssue, and_(LabUser.username == LabIssue.author, LabIssue.repo_path == repo_path)
            ).outerjoin(
                LabPullRequest, and_(LabUser.username == LabPullRequest.author, LabPullRequest.repo_path == repo_path)
            ).outerjoin(
                LabComment, and_(LabUser.username == LabComment.author, LabComment.repo_path == repo_path)
            ).filter(
                or_(
                    LabCommit.commit_id.isnot(None),
                    LabIssue.issue_number.isnot(None),
                    LabPullRequest.pr_number.isnot(None),
                    LabComment.comment_id.isnot(None)
                )
            ).group_by(LabUser.username).all()
        except Exception as e:
            # 如果表不存在或其他错误，返回空列表
            print(f"Warning: Error querying contributors: {e}")
            return []
        
        result = []
        for row in contributors_query:
            commits = row.commits or 0
            issues = row.issues or 0
            prs = row.prs or 0
            comments = row.comments or 0
            total = commits + issues + prs + comments
            
            result.append(RepoContributorStats(
                username=row.username,
                commits_count=commits,
                issues_count=issues,
                prs_count=prs,
                comments_count=comments,
                total_contributions=total
            ))
        
        # 按总贡献度排序
        result.sort(key=lambda x: x.total_contributions, reverse=True)
        return result
    
    @staticmethod
    def get_repo_activity_timeline(db: Session, repo_path: str, limit: int = 50) -> List[RepoActivityItem]:
        """获取仓库活动时间线"""
        activities = []
        
        # 提交（如果表不存在则跳过）
        try:
            commits = db.query(LabCommit).filter(
                LabCommit.repo_path == repo_path
            ).order_by(LabCommit.created_at.desc()).limit(limit).all()
            
            for commit in commits:
                activities.append(RepoActivityItem(
                    activity_type='commit',
                    activity_id=commit.commit_id,
                    author=commit.author,
                    message=commit.message,
                    created_at=commit.created_at,
                    repo_path=repo_path
                ))
        except Exception:
            pass  # 表不存在，跳过
        
        # Issues
        issues = db.query(LabIssue).filter(
            LabIssue.repo_path == repo_path
        ).order_by(LabIssue.created_at.desc()).limit(limit).all()
        
        for issue in issues:
            activities.append(RepoActivityItem(
                activity_type='issue',
                activity_id=issue.issue_number,
                author=issue.author,
                title=issue.title,
                created_at=issue.created_at,
                repo_path=repo_path
            ))
        
        # PRs (注意：PR 表可能没有 created_at，使用当前时间或跳过时间排序)
        prs = db.query(LabPullRequest).filter(
            LabPullRequest.repo_path == repo_path
        ).limit(limit).all()
        
        for pr in prs:
            # PR 没有 created_at，使用一个默认时间或从关联的 issue 获取
            # 这里简化处理，使用当前时间
            from datetime import datetime
            activities.append(RepoActivityItem(
                activity_type='pr',
                activity_id=pr.pr_number,
                author=pr.author,
                title=f"PR #{pr.pr_number}",
                created_at=datetime.utcnow(),  # 临时使用当前时间，后续可以从关联表获取
                repo_path=repo_path
            ))
        
        # 评论
        comments = db.query(LabComment).filter(
            LabComment.repo_path == repo_path
        ).order_by(LabComment.created_at.desc()).limit(limit).all()
        
        for comment in comments:
            activities.append(RepoActivityItem(
                activity_type='comment',
                activity_id=comment.comment_id,
                author=comment.author,
                message=comment.body[:100] if comment.body else None,
                created_at=comment.created_at,
                repo_path=repo_path
            ))
        
        # 按时间排序
        activities.sort(key=lambda x: x.created_at, reverse=True)
        return activities[:limit]
    
    @staticmethod
    def get_repo_stats_detail(db: Session, repo_path: str) -> RepoStatsDetail:
        """获取仓库详细统计"""
        repo = db.query(LabRepository).filter(
            LabRepository.repo_path == repo_path
        ).first()
        
        if not repo:
            raise ValueError("Repository not found")
        
        # 星标数
        star_count = db.query(func.count(LabStar.username)).filter(
            LabStar.repo_path == repo_path
        ).scalar() or 0
        
        # Issues 统计
        total_issues = db.query(func.count(LabIssue.issue_number)).filter(
            LabIssue.repo_path == repo_path
        ).scalar() or 0
        
        open_issues = db.query(func.count(LabIssue.issue_number)).filter(
            LabIssue.repo_path == repo_path,
            LabIssue.status == 'open'
        ).scalar() or 0
        
        # PRs 统计
        total_prs = db.query(func.count(LabPullRequest.pr_number)).filter(
            LabPullRequest.repo_path == repo_path
        ).scalar() or 0
        
        open_prs = db.query(func.count(LabPullRequest.pr_number)).filter(
            LabPullRequest.repo_path == repo_path,
            LabPullRequest.is_merged == False
        ).scalar() or 0
        
        # 提交数（如果表不存在则返回0）
        try:
            commit_count = db.query(func.count(LabCommit.commit_id)).filter(
                LabCommit.repo_path == repo_path
            ).scalar() or 0
        except Exception:
            commit_count = 0
        
        # 协作者数
        collaborators_count = db.query(func.count(LabCollaborator.username)).filter(
            LabCollaborator.repo_path == repo_path
        ).scalar() or 0
        
        # 分支数
        branches_count = db.query(func.count(LabBranch.branch_name)).filter(
            LabBranch.repo_path == repo_path
        ).scalar() or 0
        
        # 发布数
        releases_count = db.query(func.count(LabRelease.tag_name)).filter(
            LabRelease.repo_path == repo_path
        ).scalar() or 0
        
        return RepoStatsDetail(
            repo_path=repo.repo_path,
            owner_name=repo.owner_name,
            description=repo.description,
            is_private=repo.is_private,
            star_count=star_count,
            total_issues=total_issues,
            open_issues=open_issues,
            total_prs=total_prs,
            open_prs=open_prs,
            commit_count=commit_count,
            collaborators_count=collaborators_count,
            branches_count=branches_count,
            releases_count=releases_count
        )
    
    @staticmethod
    def get_org_member_stats(db: Session, org_name: str) -> List[OrgMemberStats]:
        """获取组织成员统计"""
        members = db.query(LabOrgMember).filter(
            LabOrgMember.org_name == org_name
        ).all()
        
        result = []
        for member in members:
            username = member.username
            
            # 仓库数
            repos_count = db.query(func.count(LabRepository.repo_path)).filter(
                LabRepository.owner_name == username
            ).scalar() or 0
            
            # 提交数（如果表不存在则返回0）
            try:
                commits_count = db.query(func.count(LabCommit.commit_id)).filter(
                    LabCommit.author == username
                ).scalar() or 0
            except Exception:
                commits_count = 0
            
            # Issues 数
            issues_count = db.query(func.count(LabIssue.issue_number)).filter(
                LabIssue.author == username
            ).scalar() or 0
            
            # PRs 数
            prs_count = db.query(func.count(LabPullRequest.pr_number)).filter(
                LabPullRequest.author == username
            ).scalar() or 0
            
            total = commits_count + issues_count + prs_count
            
            result.append(OrgMemberStats(
                username=username,
                role=member.role.value if hasattr(member.role, 'value') else str(member.role),
                repos_count=repos_count,
                commits_count=commits_count,
                issues_count=issues_count,
                prs_count=prs_count,
                total_contributions=total
            ))
        
        result.sort(key=lambda x: x.total_contributions, reverse=True)
        return result
    
    @staticmethod
    def get_org_repos_overview(db: Session, org_name: str) -> List[OrgRepoOverview]:
        """获取组织仓库总览"""
        # 获取组织成员
        members = db.query(LabOrgMember.username).filter(
            LabOrgMember.org_name == org_name
        ).all()
        member_usernames = [m[0] for m in members]
        
        if not member_usernames:
            return []
        
        # 获取成员拥有的仓库
        repos = db.query(LabRepository).filter(
            LabRepository.owner_name.in_(member_usernames)
        ).all()
        
        result = []
        for repo in repos:
            repo_path = repo.repo_path
            
            # 星标数
            star_count = db.query(func.count(LabStar.username)).filter(
                LabStar.repo_path == repo_path
            ).scalar() or 0
            
            # Issues 数
            issues_count = db.query(func.count(LabIssue.issue_number)).filter(
                LabIssue.repo_path == repo_path
            ).scalar() or 0
            
            # 提交数（如果表不存在则返回0）
            try:
                commit_count = db.query(func.count(LabCommit.commit_id)).filter(
                    LabCommit.repo_path == repo_path
                ).scalar() or 0
            except Exception:
                commit_count = 0
            
            result.append(OrgRepoOverview(
                repo_path=repo_path,
                owner_name=repo.owner_name,
                description=repo.description,
                is_private=repo.is_private,
                star_count=star_count,
                issues_count=issues_count,
                commit_count=commit_count
            ))
        
        return result


crud_lab_stats = CRUDLabStats()

