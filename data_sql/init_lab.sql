/* ============================================================
GitHub Lab 仿真系统 - 2.0 升级版 (对齐 Python 模型)
功能：实现 GitHub 业务仿真，解决 ID 缺失与 ENUM 冲突问题
============================================================
*/

-- 1. 创建并使用数据库
CREATE DATABASE IF NOT EXISTS github_lab CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE github_lab;

-- 暂时关闭外键检查，以便安全重建表
SET FOREIGN_KEY_CHECKS = 0;

-- ==========================================
-- 模块一：用户与组织
-- ==========================================

-- 1. 用户基础表 (增加了 ID 和 ROLE)
CREATE TABLE IF NOT EXISTS lab_users (
    id INT PRIMARY KEY AUTO_INCREMENT, -- 必须增加自增主键
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    bio VARCHAR(255),
    user_type VARCHAR(20) DEFAULT 'individual', -- 与 Python native_enum=False 对应
    role VARCHAR(20) DEFAULT 'user',            -- 核心角色字段
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX (username),
    INDEX (email)
) ENGINE=InnoDB;

-- 2. 用户画像详情 (外键关联 username)
CREATE TABLE IF NOT EXISTS lab_user_profiles (
    username VARCHAR(100) PRIMARY KEY,
    company VARCHAR(100),
    location VARCHAR(100),
    blog_url VARCHAR(255),
    hireable BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (username) REFERENCES lab_users(username) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 3. 组织表
CREATE TABLE IF NOT EXISTS lab_organizations (
    org_name VARCHAR(100) PRIMARY KEY,
    owner_user VARCHAR(100) NOT NULL,
    description TEXT,
    billing_email VARCHAR(150),
    FOREIGN KEY (owner_user) REFERENCES lab_users(username)
) ENGINE=InnoDB;

-- 4. 组织成员映射
CREATE TABLE IF NOT EXISTS lab_org_members (
    org_name VARCHAR(100),
    username VARCHAR(100),
    role VARCHAR(20) DEFAULT 'member', 
    PRIMARY KEY (org_name, username),
    FOREIGN KEY (org_name) REFERENCES lab_organizations(org_name),
    FOREIGN KEY (username) REFERENCES lab_users(username)
) ENGINE=InnoDB;

-- 5. 团队表
CREATE TABLE IF NOT EXISTS lab_teams (
    org_name VARCHAR(100),
    team_name VARCHAR(100),
    description VARCHAR(255),
    PRIMARY KEY (org_name, team_name),
    FOREIGN KEY (org_name) REFERENCES lab_organizations(org_name)
) ENGINE=InnoDB;

-- 6. 团队成员映射
CREATE TABLE IF NOT EXISTS lab_team_members (
    org_name VARCHAR(100),
    team_name VARCHAR(100),
    username VARCHAR(100),
    PRIMARY KEY (org_name, team_name, username),
    FOREIGN KEY (username) REFERENCES lab_users(username)
) ENGINE=InnoDB;

-- 7. SSH 公钥管理
CREATE TABLE IF NOT EXISTS lab_ssh_keys (
    key_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100),
    title VARCHAR(100),
    public_key TEXT NOT NULL,
    FOREIGN KEY (username) REFERENCES lab_users(username)
) ENGINE=InnoDB;

-- ==========================================
-- 模块二：仓库系统
-- ==========================================

-- 8. 仓库主表
CREATE TABLE IF NOT EXISTS lab_repositories (
    repo_path VARCHAR(255) PRIMARY KEY,
    owner_name VARCHAR(100) NOT NULL,
    description TEXT,
    is_private BOOLEAN DEFAULT FALSE,
    default_branch VARCHAR(50) DEFAULT 'main',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (owner_name) REFERENCES lab_users(username)
) ENGINE=InnoDB;

-- 9. 分支管理
CREATE TABLE IF NOT EXISTS lab_branches (
    repo_path VARCHAR(255),
    branch_name VARCHAR(100),
    last_commit_sha CHAR(40),
    PRIMARY KEY (repo_path, branch_name),
    FOREIGN KEY (repo_path) REFERENCES lab_repositories(repo_path) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 10. 版本发布
CREATE TABLE IF NOT EXISTS lab_releases (
    repo_path VARCHAR(255),
    tag_name VARCHAR(50),
    release_title VARCHAR(255),
    body TEXT,
    PRIMARY KEY (repo_path, tag_name),
    FOREIGN KEY (repo_path) REFERENCES lab_repositories(repo_path)
) ENGINE=InnoDB;

-- 11. 仓库协作者
CREATE TABLE IF NOT EXISTS lab_collaborators (
    repo_path VARCHAR(255),
    username VARCHAR(100),
    permission VARCHAR(20) DEFAULT 'read',
    PRIMARY KEY (repo_path, username),
    FOREIGN KEY (repo_path) REFERENCES lab_repositories(repo_path),
    FOREIGN KEY (username) REFERENCES lab_users(username)
) ENGINE=InnoDB;

-- ==========================================
-- 模块三：协作系统
-- ==========================================

-- 12. Issue 任务
CREATE TABLE IF NOT EXISTS lab_issues (
    repo_path VARCHAR(255),
    issue_number INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(100),
    status VARCHAR(20) DEFAULT 'open',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (repo_path, issue_number),
    FOREIGN KEY (repo_path) REFERENCES lab_repositories(repo_path),
    FOREIGN KEY (author) REFERENCES lab_users(username)
) ENGINE=InnoDB;

-- 13. 拉取请求 (PR)
CREATE TABLE IF NOT EXISTS lab_pull_requests (
    repo_path VARCHAR(255),
    pr_number INT NOT NULL,
    base_branch VARCHAR(50),
    head_branch VARCHAR(50),
    author VARCHAR(100),
    is_merged BOOLEAN DEFAULT FALSE,
    PRIMARY KEY (repo_path, pr_number),
    FOREIGN KEY (repo_path) REFERENCES lab_repositories(repo_path)
) ENGINE=InnoDB;

-- 14. 标签系统
CREATE TABLE IF NOT EXISTS lab_labels (
    repo_path VARCHAR(255),
    label_name VARCHAR(50),
    color_code VARCHAR(7),
    PRIMARY KEY (repo_path, label_name),
    FOREIGN KEY (repo_path) REFERENCES lab_repositories(repo_path)
) ENGINE=InnoDB;

-- 15. 评论系统
CREATE TABLE IF NOT EXISTS lab_comments (
    comment_id BIGINT PRIMARY KEY AUTO_INCREMENT,
    repo_path VARCHAR(255),
    target_type VARCHAR(20) NOT NULL, -- issue 或 pr
    target_number INT NOT NULL,
    author VARCHAR(100),
    body TEXT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (author) REFERENCES lab_users(username)
) ENGINE=InnoDB;

-- ==========================================
-- 模块四：社交与系统
-- ==========================================

-- 16. 星标点赞
CREATE TABLE IF NOT EXISTS lab_stars (
    username VARCHAR(100),
    repo_path VARCHAR(255),
    starred_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (username, repo_path),
    FOREIGN KEY (username) REFERENCES lab_users(username),
    FOREIGN KEY (repo_path) REFERENCES lab_repositories(repo_path)
) ENGINE=InnoDB;

-- 17. 关注关系
CREATE TABLE IF NOT EXISTS lab_follows (
    follower VARCHAR(100),
    following VARCHAR(100),
    PRIMARY KEY (follower, following),
    FOREIGN KEY (follower) REFERENCES lab_users(username),
    FOREIGN KEY (following) REFERENCES lab_users(username)
) ENGINE=InnoDB;

-- 18. 密钥管理
CREATE TABLE IF NOT EXISTS lab_repo_secrets (
    repo_path VARCHAR(255),
    secret_name VARCHAR(100),
    secret_value TEXT,
    PRIMARY KEY (repo_path, secret_name),
    FOREIGN KEY (repo_path) REFERENCES lab_repositories(repo_path)
) ENGINE=InnoDB;

-- 19. Webhook
CREATE TABLE IF NOT EXISTS lab_webhooks (
    id INT PRIMARY KEY AUTO_INCREMENT,
    repo_path VARCHAR(255),
    target_url VARCHAR(255),
    event_type VARCHAR(50),
    FOREIGN KEY (repo_path) REFERENCES lab_repositories(repo_path)
) ENGINE=InnoDB;

-- 20. 审计日志
CREATE TABLE IF NOT EXISTS lab_audit_logs (
    log_id BIGINT PRIMARY KEY AUTO_INCREMENT,
    operator VARCHAR(100),
    action VARCHAR(50),
    target VARCHAR(255),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ==========================================
-- 模块五：核心视图 (与 1.0 版本保持一致)
-- ==========================================

CREATE OR REPLACE VIEW v_repo_stats AS
SELECT 
    r.repo_path,
    r.owner_name,
    (SELECT COUNT(*) FROM lab_stars s WHERE s.repo_path = r.repo_path) AS star_count,
    (SELECT COUNT(*) FROM lab_issues i WHERE i.repo_path = r.repo_path AND i.status = 'open') AS open_issues,
    (SELECT COUNT(*) FROM lab_pull_requests p WHERE p.repo_path = r.repo_path AND p.is_merged = FALSE) AS open_prs
FROM lab_repositories r;

CREATE OR REPLACE VIEW v_user_influence AS
SELECT 
    u.username,
    (SELECT COUNT(*) FROM lab_follows f WHERE f.following = u.username) AS follower_count,
    (SELECT COUNT(*) FROM lab_repositories r WHERE r.owner_name = u.username) AS owned_repos
FROM lab_users u;

CREATE OR REPLACE VIEW v_recent_activity AS
SELECT operator, action, target, created_at FROM lab_audit_logs 
ORDER BY created_at DESC LIMIT 100;

CREATE OR REPLACE VIEW v_org_structure AS
SELECT org_name, username, role FROM lab_org_members;

CREATE OR REPLACE VIEW v_pending_tasks AS
SELECT repo_path, issue_number, title, author FROM lab_issues WHERE status = 'open';

-- 开启外键检查
SET FOREIGN_KEY_CHECKS = 1;