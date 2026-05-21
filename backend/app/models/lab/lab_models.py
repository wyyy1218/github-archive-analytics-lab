from sqlalchemy import DateTime, ForeignKey, Text, Boolean, BigInteger, CheckConstraint, PrimaryKeyConstraint
from sqlalchemy import Column, Integer, String, Enum as SQLAlchemyEnum
from sqlalchemy.orm import relationship
from app.db.base_class import Base # 确保你有一个 Base 类
import datetime
import enum

# --- 模块一：用户与组织 ---
class UserType(str, enum.Enum):
    INDIVIDUAL = "individual"
    BOT = "bot"

class UserRole(str, enum.Enum):
    USER = "user"           # 普通开发者
    ORG = "organization"    # 组织机构
    ADMIN = "admin"         # 系统管理员

# --- 在 UserRole 下方添加 ---
class PermissionType(str, enum.Enum):
    READ = "read"
    TRIAGE = "triage"
    WRITE = "write"
    MAINTAIN = "maintain"
    ADMIN = "admin"

class CommentTargetType(str, enum.Enum):
    ISSUE = "issue"
    PR = "pr"

class IssueStatus(str, enum.Enum):
    OPEN = "open"
    CLOSED = "closed"

class OrgMemberRole(str, enum.Enum):
    OWNER = "owner"
    MEMBER = "member"

class LabUser(Base):
    __tablename__ = "lab_users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True)
    email = Column(String(100), unique=True, index=True)
    password_hash = Column(String(255))

    bio = Column(String(255), nullable=True)
    #user_type = Column(SQLAlchemyEnum(UserType, native_enum=False), default=UserType.INDIVIDUAL)
    user_type = Column(String(20), default="individual")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    role = Column(SQLAlchemyEnum(UserRole, native_enum=False), default=UserRole.USER)
    
    # 关系映射
    profile = relationship("LabUserProfile", back_populates="user", uselist=False)
    repos = relationship("LabRepository", back_populates="owner")

class LabUserProfile(Base):
    __tablename__ = "lab_user_profiles"
    username = Column(String(100), ForeignKey("lab_users.username"), primary_key=True)
    company = Column(String(100))
    location = Column(String(100))
    blog_url = Column(String(255))
    hireable = Column(Boolean, default=False)
    
    user = relationship("LabUser", back_populates="profile")

class LabOrganization(Base):
    __tablename__ = "lab_organizations"
    org_name = Column(String(100), primary_key=True)
    owner_user = Column(String(100), ForeignKey("lab_users.username"), nullable=False)
    description = Column(Text)
    billing_email = Column(String(150))

class LabOrgMember(Base):
    __tablename__ = "lab_org_members"
    org_name = Column(String(100), ForeignKey("lab_organizations.org_name"), primary_key=True)
    username = Column(String(100), ForeignKey("lab_users.username"), primary_key=True)
    role = Column(SQLAlchemyEnum(OrgMemberRole, native_enum=False), default=OrgMemberRole.MEMBER)

class LabTeam(Base):
    __tablename__ = "lab_teams"
    org_name = Column(String(100), ForeignKey("lab_organizations.org_name"), primary_key=True)
    team_name = Column(String(100), primary_key=True)
    description = Column(String(255))

class LabTeamMember(Base):
    __tablename__ = "lab_team_members"
    org_name = Column(String(100), primary_key=True)
    team_name = Column(String(100), primary_key=True)
    username = Column(String(100), ForeignKey("lab_users.username"), primary_key=True)
    __table_args__ = (
        PrimaryKeyConstraint('org_name', 'team_name', 'username'),
    )

class LabSSHKey(Base):
    __tablename__ = "lab_ssh_keys"
    key_id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(100), ForeignKey("lab_users.username"))
    title = Column(String(100))
    public_key = Column(Text, nullable=False)

# --- 模块二：仓库系统 ---

class LabRepository(Base):
    __tablename__ = "lab_repositories"
    repo_path = Column(String(255), primary_key=True) # 如 'owner/name'
    owner_name = Column(String(100), ForeignKey("lab_users.username"), nullable=False)
    description = Column(Text)
    is_private = Column(Boolean, default=False)
    default_branch = Column(String(50), default='main')
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    owner = relationship("LabUser", back_populates="repos")
    issues = relationship("LabIssue", back_populates="repository")

class LabBranch(Base):
    __tablename__ = "lab_branches"
    repo_path = Column(String(255), ForeignKey("lab_repositories.repo_path", ondelete="CASCADE"), primary_key=True)
    branch_name = Column(String(100), primary_key=True)
    last_commit_sha = Column(String(40))

class LabCommit(Base):
    __tablename__ = "lab_commits"
    commit_id = Column(BigInteger, primary_key=True, autoincrement=True)
    repo_path = Column(String(255), ForeignKey("lab_repositories.repo_path", ondelete="CASCADE"), nullable=False)
    branch_name = Column(String(100), nullable=False)
    commit_sha = Column(String(40), nullable=False, index=True)
    author = Column(String(100), ForeignKey("lab_users.username"))
    message = Column(Text)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    parent_sha = Column(String(40))

class LabFileChange(Base):
    __tablename__ = "lab_file_changes"
    change_id = Column(BigInteger, primary_key=True, autoincrement=True)
    commit_id = Column(BigInteger, ForeignKey("lab_commits.commit_id", ondelete="CASCADE"), nullable=False)
    file_path = Column(String(500), nullable=False)
    change_type = Column(String(20), nullable=False)  # 'added', 'modified', 'deleted'
    file_content = Column(Text)  # 文件内容

class LabRelease(Base):
    __tablename__ = "lab_releases"
    repo_path = Column(String(255), ForeignKey("lab_repositories.repo_path"), primary_key=True)
    tag_name = Column(String(50), primary_key=True)
    release_title = Column(String(255))
    body = Column(Text)

class LabCollaborator(Base):
    __tablename__ = "lab_collaborators"
    repo_path = Column(String(255), ForeignKey("lab_repositories.repo_path"), primary_key=True)
    username = Column(String(100), ForeignKey("lab_users.username"), primary_key=True)
    permission = Column(SQLAlchemyEnum(PermissionType, native_enum=False), default=PermissionType.READ)

# --- 模块三：协作系统 ---

class LabIssue(Base):
    __tablename__ = "lab_issues"
    repo_path = Column(String(255), ForeignKey("lab_repositories.repo_path"), primary_key=True)
    issue_number = Column(Integer, primary_key=True) # 复合主键
    title = Column(String(255), nullable=False)
    author = Column(String(100), ForeignKey("lab_users.username"))
    status = Column(SQLAlchemyEnum(IssueStatus, native_enum=False), default=IssueStatus.OPEN)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    repository = relationship("LabRepository", back_populates="issues")

class LabPullRequest(Base):
    __tablename__ = "lab_pull_requests"
    repo_path = Column(String(255), ForeignKey("lab_repositories.repo_path"), primary_key=True)
    pr_number = Column(Integer, primary_key=True)
    base_branch = Column(String(50))
    head_branch = Column(String(50))
    author = Column(String(100), ForeignKey("lab_users.username"))
    is_merged = Column(Boolean, default=False)

class LabLabel(Base):
    __tablename__ = "lab_labels"
    repo_path = Column(String(255), ForeignKey("lab_repositories.repo_path"), primary_key=True)
    label_name = Column(String(50), primary_key=True)
    color_code = Column(String(7)) # 存储 #RRGGBB

class LabComment(Base):
    __tablename__ = "lab_comments"
    comment_id = Column(BigInteger, primary_key=True, autoincrement=True)
    repo_path = Column(String(255))
    target_type = Column(SQLAlchemyEnum(CommentTargetType, native_enum=False), nullable=False)
    target_number = Column(Integer, nullable=False)
    author = Column(String(100), ForeignKey("lab_users.username"))
    body = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# --- 模块四：社交与系统 (Star, Follow, Secret, Webhook, Audit) ---

class LabStar(Base):
    __tablename__ = "lab_stars"
    username = Column(String(100), ForeignKey("lab_users.username"), primary_key=True)
    repo_path = Column(String(255), ForeignKey("lab_repositories.repo_path"), primary_key=True)
    starred_at = Column(DateTime, default=datetime.datetime.utcnow)

class LabFollow(Base):
    __tablename__ = "lab_follows"
    follower = Column(String(100), ForeignKey("lab_users.username"), primary_key=True)
    following = Column(String(100), ForeignKey("lab_users.username"), primary_key=True)

class LabRepoSecret(Base):
    __tablename__ = "lab_repo_secrets"
    repo_path = Column(String(255), ForeignKey("lab_repositories.repo_path"), primary_key=True)
    secret_name = Column(String(100), primary_key=True)
    secret_value = Column(Text) # 在实际业务中这里应存储加密后的内容

class LabWebhook(Base):
    __tablename__ = "lab_webhooks"
    id = Column(Integer, primary_key=True, autoincrement=True)
    repo_path = Column(String(255), ForeignKey("lab_repositories.repo_path"))
    target_url = Column(String(255))
    event_type = Column(String(50))

class LabAuditLog(Base):
    __tablename__ = "lab_audit_logs"
    log_id = Column(BigInteger, primary_key=True, autoincrement=True)
    operator = Column(String(100))
    action = Column(String(50))
    target = Column(String(255))
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

# --- 模块五：核心视图映射 ---

class VRepoStats(Base):
    __tablename__ = "v_repo_stats"
    # 视图也需要指定主键供 SQLAlchemy 识别
    repo_path = Column(String(255), primary_key=True)
    owner_name = Column(String(100))
    star_count = Column(Integer)
    open_issues = Column(Integer)
    open_prs = Column(Integer)

    # 告诉 SQLAlchemy 这是只读的，不要尝试对其进行增删改
    __mapper_args__ = {"primary_key": [repo_path]}

class VUserInfluence(Base):
    __tablename__ = "v_user_influence"
    username = Column(String(100), primary_key=True)
    follower_count = Column(Integer)
    owned_repos = Column(Integer)
    
    __mapper_args__ = {"primary_key": [username]}

class VRecentActivity(Base):
    __tablename__ = "v_recent_activity"
    # 视图映射需指定一个主键，尽管物理层没有，我们用 operator+created_at 模拟
    operator = Column(String(100), primary_key=True)
    action = Column(String(50))
    target = Column(String(255))
    created_at = Column(DateTime, primary_key=True)
    __mapper_args__ = {"primary_key": [operator, created_at]}

class VOrgStructure(Base):
    __tablename__ = "v_org_structure"
    org_name = Column(String(100), primary_key=True)
    username = Column(String(100), primary_key=True)
    role = Column(String(50))
    __mapper_args__ = {"primary_key": [org_name, username]}

class VPendingTask(Base):
    __tablename__ = "v_pending_tasks"
    repo_path = Column(String(255), primary_key=True)
    issue_number = Column(Integer, primary_key=True)
    title = Column(String(255))
    author = Column(String(100))
    __mapper_args__ = {"primary_key": [repo_path, issue_number]}