-- ==========================================
-- 添加提交记录表（用于查看提交历史）
-- 修复版本：确保字符集和排序规则匹配
-- ==========================================

USE github_lab;

-- 暂时关闭外键检查
SET FOREIGN_KEY_CHECKS = 0;

-- 如果表已存在，先删除（可选，如果需要重建）
-- DROP TABLE IF EXISTS lab_file_changes;
-- DROP TABLE IF EXISTS lab_commits;

-- 确保 lab_repositories 表的 repo_path 列使用正确的字符集
-- 如果表已存在但字符集不匹配，需要先修改
ALTER TABLE lab_repositories 
MODIFY COLUMN repo_path VARCHAR(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL;

-- 提交记录表
CREATE TABLE IF NOT EXISTS lab_commits (
    commit_id BIGINT PRIMARY KEY AUTO_INCREMENT,
    repo_path VARCHAR(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
    branch_name VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
    commit_sha VARCHAR(40) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
    author VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
    message TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    parent_sha VARCHAR(40) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
    INDEX idx_repo_branch (repo_path, branch_name),
    INDEX idx_sha (commit_sha),
    FOREIGN KEY (repo_path) REFERENCES lab_repositories(repo_path) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 文件变更记录表
CREATE TABLE IF NOT EXISTS lab_file_changes (
    change_id BIGINT PRIMARY KEY AUTO_INCREMENT,
    commit_id BIGINT NOT NULL,
    file_path VARCHAR(500) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
    change_type VARCHAR(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
    file_content LONGTEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
    FOREIGN KEY (commit_id) REFERENCES lab_commits(commit_id) ON DELETE CASCADE,
    INDEX idx_commit (commit_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 重新开启外键检查
SET FOREIGN_KEY_CHECKS = 1;


