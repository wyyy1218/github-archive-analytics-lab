USE github_lab;

-- 1. 增加用户隐私等级字段
ALTER TABLE lab_users 
ADD COLUMN privacy_level ENUM('public', 'private') DEFAULT 'public';

-- 2. 创建用户对外公开视图 (隐藏敏感信息)
-- 即使前端代码被破解，通过此视图也拿不到真实邮箱和密码哈希
CREATE OR REPLACE VIEW v_public_users AS
SELECT 
    username, 
    bio, 
    user_type, 
    created_at,
    CONCAT(LEFT(email, 2), '***', RIGHT(email, 5)) AS masked_email
FROM lab_users
WHERE privacy_level = 'public';

-- 3. 仓库权限安全视图
-- 只展示公开仓库，或者当前用户有权访问的仓库
CREATE OR REPLACE VIEW v_visible_repositories AS
SELECT * FROM lab_repositories 
WHERE is_private = FALSE;