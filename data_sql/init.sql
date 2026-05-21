-- ==========================================
-- GitHub Analytics 终极修正版初始化脚本
-- 已适配 pull_requests 完整字段及 ISO 日期格式
-- ==========================================

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

CREATE DATABASE IF NOT EXISTS github_archive_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE github_archive_db;

-- 1. 用户基础表
CREATE TABLE IF NOT EXISTS users (
    user_id BIGINT PRIMARY KEY,      
    login VARCHAR(255) NOT NULL,
    avatar_url TEXT,                 
    profile_url TEXT,
    UNIQUE INDEX idx_user_login (login)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. 仓库基础表
CREATE TABLE IF NOT EXISTS repositories (
    repo_id BIGINT PRIMARY KEY,
    full_name VARCHAR(255) NOT NULL,   
    repo_url TEXT,                   
    owner_login VARCHAR(255),        
    repo_name VARCHAR(255),
    UNIQUE INDEX idx_repo_full_name (full_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. 用户详情表
CREATE TABLE IF NOT EXISTS users_detail (
    login VARCHAR(255) PRIMARY KEY,
    user_id BIGINT UNIQUE,
    name VARCHAR(255),
    email VARCHAR(255) COMMENT '隐私脱敏字段',
    bio TEXT,
    company VARCHAR(255),
    location VARCHAR(255),
    followers INT DEFAULT 0,
    following INT DEFAULT 0,
    public_repos INT DEFAULT 0,
    created_at DATETIME,
    updated_at DATETIME,
    html_url VARCHAR(500)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. 仓库详情表
CREATE TABLE IF NOT EXISTS repositories_detail (
    full_name VARCHAR(255) PRIMARY KEY,
    repo_id BIGINT UNIQUE,
    description TEXT,
    stargazers_count INT DEFAULT 0,
    forks_count INT DEFAULT 0,
    license_name VARCHAR(100),
    language VARCHAR(100),
    created_at DATETIME,
    updated_at DATETIME,
    is_private BOOLEAN DEFAULT FALSE,
    open_issues_count INT DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. 事件流水表
CREATE TABLE IF NOT EXISTS events (
    event_id BIGINT PRIMARY KEY,
    event_type VARCHAR(50),          
    created_at DATETIME,             
    actor_id BIGINT,                 
    repo_id BIGINT,
    INDEX idx_actor_time (actor_id, created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 6. 用户关注关系表
CREATE TABLE IF NOT EXISTS user_follows (
    follower_login VARCHAR(255),
    followee_login VARCHAR(255),
    follower_id BIGINT,
    followee_id BIGINT,
    fetched_at DATETIME,
    PRIMARY KEY (follower_login, followee_login)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 7. 仓库贡献者表
CREATE TABLE IF NOT EXISTS repo_contributors (
    repo_id BIGINT,
    user_id BIGINT,
    login VARCHAR(255),
    contributions INT DEFAULT 0,
    avatar_url VARCHAR(500),
    html_url VARCHAR(500),
    PRIMARY KEY (repo_id, user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 8. Pull Requests 表 (已按要求更新完整字段)
CREATE TABLE IF NOT EXISTS pull_requests (
    github_pr_id BIGINT PRIMARY KEY,
    repo_id BIGINT,
    number INT,
    state VARCHAR(50),
    title TEXT,
    body TEXT,                       -- 新增
    user_id BIGINT,                  -- 新增
    user_login VARCHAR(255),
    created_at DATETIME,
    updated_at DATETIME,             -- 新增
    closed_at DATETIME,              -- 新增
    merged_at DATETIME,
    base_branch VARCHAR(255),        -- 新增
    head_branch VARCHAR(255)         -- 新增
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 9. 仓库分支信息表
CREATE TABLE IF NOT EXISTS repo_branches (
    commit_sha VARCHAR(100) PRIMARY KEY,
    repo_id BIGINT,
    branch_name VARCHAR(255),
    commit_url VARCHAR(500),
    protected BOOLEAN DEFAULT FALSE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 10. 仓库标签表
CREATE TABLE IF NOT EXISTS repo_topics (
    repo_id BIGINT,
    topic_name VARCHAR(100),
    fetched_at DATETIME,
    PRIMARY KEY (repo_id, topic_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 11. 星标记录表
CREATE TABLE IF NOT EXISTS stargazers (
    event_id BIGINT PRIMARY KEY,
    repo_id BIGINT,
    user_id BIGINT,
    starred_at DATETIME,
    action VARCHAR(50)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 12. 审计日志表
CREATE TABLE IF NOT EXISTS audit_logs (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    target_login VARCHAR(255),
    changed_field VARCHAR(50),
    old_value TEXT,
    change_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ==========================================
-- 约束与触发器
-- ==========================================

-- 外键关联
ALTER TABLE users_detail ADD CONSTRAINT fk_ud_login FOREIGN KEY (login) REFERENCES users(login) ON DELETE CASCADE;
ALTER TABLE repositories_detail ADD CONSTRAINT fk_rd_full_name FOREIGN KEY (full_name) REFERENCES repositories(full_name) ON DELETE CASCADE;
ALTER TABLE user_follows ADD CONSTRAINT fk_f_follower FOREIGN KEY (follower_login) REFERENCES users(login);
ALTER TABLE user_follows ADD CONSTRAINT fk_f_followee FOREIGN KEY (followee_login) REFERENCES users(login);
ALTER TABLE repo_contributors ADD CONSTRAINT fk_c_login FOREIGN KEY (login) REFERENCES users(login);
ALTER TABLE events ADD CONSTRAINT fk_e_actor FOREIGN KEY (actor_id) REFERENCES users(user_id);
ALTER TABLE events ADD CONSTRAINT fk_e_repo FOREIGN KEY (repo_id) REFERENCES repositories(repo_id);
ALTER TABLE pull_requests ADD CONSTRAINT fk_pr_repo FOREIGN KEY (repo_id) REFERENCES repositories(repo_id);
ALTER TABLE repo_branches ADD CONSTRAINT fk_b_repo FOREIGN KEY (repo_id) REFERENCES repositories(repo_id);

DELIMITER //

-- 自关注检查触发器
CREATE TRIGGER check_self_follow
BEFORE INSERT ON user_follows FOR EACH ROW
BEGIN
    IF NEW.follower_login = NEW.followee_login THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Error: A user cannot follow themselves.';
    END IF;
END //

-- Star 自动计数触发器
CREATE TRIGGER after_star_insert
AFTER INSERT ON stargazers FOR EACH ROW
BEGIN
    UPDATE repositories_detail SET stargazers_count = stargazers_count + 1 WHERE repo_id = NEW.repo_id;
END //

DELIMITER ;

SET FOREIGN_KEY_CHECKS = 1;