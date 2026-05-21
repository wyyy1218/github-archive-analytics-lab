/* ============================================================
GitHub Lab 2.0 全表模拟数据填充脚本 (20 表 x 10 条)
============================================================ */

USE github_lab;
SET FOREIGN_KEY_CHECKS = 0; -- 暂时关闭外键约束以确保灌入顺畅

-- 1. lab_users (用户表)
INSERT INTO lab_users (id, username, email, password_hash, bio, user_type, role) VALUES
(1, 'linus_torvalds', 'linus@linux.org', 'hash_1', 'Creator of Linux & Git', 'individual', 'admin'),
(2, 'tiangolo', 'sebastian@fastapi.com', 'hash_2', 'Creator of FastAPI', 'individual', 'user'),
(3, 'tech_giant_org', 'admin@giant.com', 'hash_3', 'Corporate Account', 'individual', 'organization'),
(4, 'coder_zero', 'zero@dev.com', 'hash_4', 'Full stack enthusiast', 'individual', 'user'),
(5, 'python_fan', 'py@script.py', 'hash_5', 'I love indentations', 'individual', 'user'),
(6, 'github_bot_01', 'bot@lab.com', 'hash_6', 'Automated assistant', 'bot', 'user'),
(7, 'alice_wonder', 'alice@wonderland.io', 'hash_7', 'Security researcher', 'individual', 'user'),
(8, 'bob_builder', 'bob@construct.com', 'hash_8', 'Infrastructure is code', 'individual', 'user'),
(9, 'data_wizard', 'wizard@data.com', 'hash_9', 'Numbers never lie', 'individual', 'user'),
(10, 'backend_hero', 'db@server.com', 'hash_10', 'Query optimization expert', 'individual', 'user');

-- 2. lab_user_profiles (画像详情)
INSERT INTO lab_user_profiles (username, company, location, blog_url, hireable) VALUES
('linus_torvalds', 'Linux Foundation', 'USA', 'https://kernel.org', FALSE),
('tiangolo', 'FastAPI Inc', 'Berlin', 'https://tiangolo.com', TRUE),
('coder_zero', 'Freelance', 'Shanghai', 'https://zero.dev', TRUE),
('alice_wonder', 'CyberSec', 'London', 'https://alice.sec', TRUE),
('bob_builder', 'CloudNative', 'Berlin', 'https://bob.build', FALSE),
('data_wizard', 'DataLab', 'Tokyo', 'https://data.wizard', TRUE),
('backend_hero', 'DB Masters', 'Singapore', 'https://backend.hero', FALSE),
('python_fan', 'PSF', 'New York', 'https://python.org', FALSE),
('tech_giant_org', 'Giant Corp', 'Silicon Valley', 'https://giant.com', FALSE),
('github_bot_01', 'GitHub', 'San Francisco', 'https://github.com', FALSE);

-- 3. lab_organizations (组织)
INSERT INTO lab_organizations (org_name, owner_user, description) VALUES
('linux_foundation', 'linus_torvalds', 'Support Open Source'),
('fastapi_team', 'tiangolo', 'The team behind FastAPI'),
('giant_corp', 'tech_giant_org', 'Enterprise Solutions'),
('security_alliance', 'alice_wonder', 'Making web safer'),
('cloud_native_org', 'bob_builder', 'K8s and more'),
('python_specialists', 'python_fan', 'Expert Py Devs'),
('data_science_group', 'data_wizard', 'Big data analysis'),
('backend_builders', 'backend_hero', 'Database & API Experts'),
('open_source_bots', 'github_bot_01', 'Automation tools'),
('startup_accelerator', 'coder_zero', 'Investing in devs');

-- 4. lab_org_members (组织成员)
INSERT INTO lab_org_members (org_name, username, role) VALUES
('linux_foundation', 'linus_torvalds', 'owner'),
('linux_foundation', 'coder_zero', 'member'),
('fastapi_team', 'tiangolo', 'owner'),
('fastapi_team', 'python_fan', 'member'),
('giant_corp', 'tech_giant_org', 'owner'),
('giant_corp', 'backend_hero', 'member'),
('security_alliance', 'alice_wonder', 'owner'),
('security_alliance', 'bob_builder', 'member'),
('cloud_native_org', 'bob_builder', 'owner'),
('data_science_group', 'data_wizard', 'owner');

-- 5. lab_teams (团队)
INSERT INTO lab_teams (org_name, team_name, description) VALUES
('linux_foundation', 'Kernel-Core', 'Kernel Maintainers'),
('linux_foundation', 'Git-Team', 'Git Devs'),
('fastapi_team', 'Docs-Group', 'Documentation Writers'),
('fastapi_team', 'Middleware-Team', 'Logic Handlers'),
('giant_corp', 'Cloud-Dept', 'Internal Infrastructure'),
('giant_corp', 'AI-Lab', 'Machine Learning Research'),
('security_alliance', 'Red-Team', 'Penetration Testing'),
('cloud_native_org', 'SRE-Team', 'Site Reliability'),
('data_science_group', 'ML-Eng', 'Data modeling'),
('backend_builders', 'SQL-Tuning', 'DB Optimization');

-- 6. lab_team_members (团队成员)
INSERT INTO lab_team_members (org_name, team_name, username) VALUES
('linux_foundation', 'Kernel-Core', 'linus_torvalds'),
('linux_foundation', 'Kernel-Core', 'coder_zero'),
('fastapi_team', 'Docs-Group', 'tiangolo'),
('fastapi_team', 'Docs-Group', 'python_fan'),
('giant_corp', 'Cloud-Dept', 'backend_hero'),
('security_alliance', 'Red-Team', 'alice_wonder'),
('cloud_native_org', 'SRE-Team', 'bob_builder'),
('data_science_group', 'ML-Eng', 'data_wizard'),
('backend_builders', 'SQL-Tuning', 'backend_hero'),
('linux_foundation', 'Git-Team', 'linus_torvalds');

-- 7. lab_ssh_keys (SSH公钥)
INSERT INTO lab_ssh_keys (username, title, public_key) VALUES
('linus_torvalds', 'Work Laptop', 'ssh-rsa AAAAB3...'),
('tiangolo', 'MacBook Pro', 'ssh-rsa BBBBC4...'),
('coder_zero', 'Linux Desktop', 'ssh-rsa CCCCD5...'),
('alice_wonder', 'Secure Vault', 'ssh-rsa DDDDE6...'),
('bob_builder', 'Home PC', 'ssh-rsa EEEEF7...'),
('data_wizard', 'Lab Machine', 'ssh-rsa FFFFG8...'),
('backend_hero', 'Server Access', 'ssh-rsa GGGGH9...'),
('python_fan', 'Mini Mac', 'ssh-rsa HHHHI0...'),
('tech_giant_org', 'Root Key', 'ssh-rsa IIIIJ1...'),
('github_bot_01', 'Bot Secret', 'ssh-rsa JJJJK2...');

-- 8. lab_repositories (仓库)
INSERT INTO lab_repositories (repo_path, owner_name, description, is_private) VALUES
('linus_torvalds/linux', 'linus_torvalds', 'The Linux kernel', FALSE),
('tiangolo/fastapi', 'tiangolo', 'High performance API framework', FALSE),
('giant_corp/secret-engine', 'tech_giant_org', 'Proprietary tech', TRUE),
('coder_zero/demo-app', 'coder_zero', 'Learning project', FALSE),
('python_fan/script-utils', 'python_fan', 'Automate anything', FALSE),
('alice_wonder/scanner', 'alice_wonder', 'Vulnerability detection', FALSE),
('bob_builder/terraform-aws', 'bob_builder', 'Infrastructure modules', FALSE),
('data_wizard/pandas-plus', 'data_wizard', 'Data analysis tools', FALSE),
('backend_hero/orm-helper', 'backend_hero', 'SQL toolkit', FALSE),
('github_bot_01/notifier', 'github_bot_01', 'Auto webhooks', FALSE);

-- 9. lab_branches (分支)
INSERT INTO lab_branches (repo_path, branch_name, last_commit_sha) VALUES
('linus_torvalds/linux', 'main', 'sha111...'),
('linus_torvalds/linux', 'v6.0-rc', 'sha222...'),
('tiangolo/fastapi', 'master', 'sha333...'),
('tiangolo/fastapi', 'dev', 'sha444...'),
('giant_corp/secret-engine', 'main', 'sha555...'),
('coder_zero/demo-app', 'main', 'sha666...'),
('alice_wonder/scanner', 'patch-1', 'sha777...'),
('bob_builder/terraform-aws', 'main', 'sha888...'),
('data_wizard/pandas-plus', 'fix-null', 'sha999...'),
('backend_hero/orm-helper', 'main', 'sha000...');

-- 10. lab_releases (发布)
INSERT INTO lab_releases (repo_path, tag_name, release_title, body) VALUES
('linus_torvalds/linux', 'v6.5', 'Stable 6.5', 'Big update'),
('tiangolo/fastapi', 'v0.103.0', 'New Features', 'Pydantic v2 support'),
('alice_wonder/scanner', 'v1.0', 'Initial Release', 'First stable version'),
('bob_builder/terraform-aws', 'v2.1', 'AWS Update', 'Support for new regions'),
('data_wizard/pandas-plus', 'v0.5', 'Alpha', 'Use with caution'),
('backend_hero/orm-helper', 'v3.0', 'Breaking Changes', 'New API'),
('github_bot_01/notifier', 'v1.2', 'Bugfix', 'Fixed minor crash'),
('python_fan/script-utils', 'v0.9', 'Beta', 'Almost ready'),
('coder_zero/demo-app', 'v0.1', 'WIP', 'Work in progress'),
('linus_torvalds/linux', 'v6.4', 'Prior Release', 'Old version');

-- 11. lab_collaborators (协作者)
INSERT INTO lab_collaborators (repo_path, username, permission) VALUES
('linus_torvalds/linux', 'coder_zero', 'write'),
('tiangolo/fastapi', 'python_fan', 'maintain'),
('giant_corp/secret-engine', 'backend_hero', 'admin'),
('alice_wonder/scanner', 'bob_builder', 'read'),
('bob_builder/terraform-aws', 'data_wizard', 'read'),
('data_wizard/pandas-plus', 'tiangolo', 'write'),
('backend_hero/orm-helper', 'coder_zero', 'admin'),
('github_bot_01/notifier', 'alice_wonder', 'read'),
('python_fan/script-utils', 'backend_hero', 'write'),
('coder_zero/demo-app', 'linus_torvalds', 'admin');

-- 12. lab_issues (Issue)
INSERT INTO lab_issues (repo_path, issue_number, title, author, status) VALUES
('linus_torvalds/linux', 1, 'Memory leak in driver', 'coder_zero', 'open'),
('tiangolo/fastapi', 101, 'Request timeout error', 'python_fan', 'open'),
('giant_corp/secret-engine', 5, 'Encryption slow', 'backend_hero', 'closed'),
('alice_wonder/scanner', 12, 'False positive in SQLi', 'bob_builder', 'open'),
('bob_builder/terraform-aws', 8, 'Add Azure support?', 'data_wizard', 'open'),
('data_wizard/pandas-plus', 3, 'Import error', 'tiangolo', 'closed'),
('backend_hero/orm-helper', 20, 'Add SQLite support', 'coder_zero', 'open'),
('github_bot_01/notifier', 1, 'Webhook failing', 'alice_wonder', 'open'),
('python_fan/script-utils', 4, 'Script hangs', 'backend_hero', 'closed'),
('coder_zero/demo-app', 2, 'Color scheme update', 'linus_torvalds', 'open');

-- 13. lab_pull_requests (PR)
INSERT INTO lab_pull_requests (repo_path, pr_number, base_branch, head_branch, author, is_merged) VALUES
('linus_torvalds/linux', 2, 'main', 'fix-mem', 'coder_zero', TRUE),
('tiangolo/fastapi', 102, 'master', 'timeout-patch', 'python_fan', FALSE),
('alice_wonder/scanner', 13, 'main', 'sqli-fix', 'bob_builder', FALSE),
('data_wizard/pandas-plus', 4, 'main', 'import-fix', 'tiangolo', TRUE),
('backend_hero/orm-helper', 21, 'main', 'sqlite-add', 'coder_zero', FALSE),
('github_bot_01/notifier', 2, 'main', 'bug-fix', 'alice_wonder', TRUE),
('python_fan/script-utils', 5, 'main', 'perf-fix', 'backend_hero', TRUE),
('bob_builder/terraform-aws', 9, 'main', 'azure-feat', 'data_wizard', FALSE),
('coder_zero/demo-app', 3, 'main', 'ui-update', 'linus_torvalds', FALSE),
('linus_torvalds/linux', 3, 'main', 'driver-up', 'coder_zero', FALSE);

-- 14. lab_labels (标签)
INSERT INTO lab_labels (repo_path, label_name, color_code) VALUES
('linus_torvalds/linux', 'bug', '#FF0000'),
('tiangolo/fastapi', 'enhancement', '#00FF00'),
('giant_corp/secret-engine', 'security', '#0000FF'),
('alice_wonder/scanner', 'help wanted', '#FFFF00'),
('bob_builder/terraform-aws', 'duplicate', '#CCCCCC'),
('data_wizard/pandas-plus', 'good first issue', '#00FFFF'),
('backend_hero/orm-helper', 'documentation', '#FFAA00'),
('github_bot_01/notifier', 'wontfix', '#555555'),
('python_fan/script-utils', 'question', '#AA00AA'),
('coder_zero/demo-app', 'invalid', '#000000');

-- 15. lab_comments (评论)
INSERT INTO lab_comments (repo_path, target_type, target_number, author, body) VALUES
('linus_torvalds/linux', 'issue', 1, 'linus_torvalds', 'Please fix the indent.'),
('tiangolo/fastapi', 'issue', 101, 'tiangolo', 'Working on this now.'),
('alice_wonder/scanner', 'issue', 12, 'alice_wonder', 'Can you provide logs?'),
('data_wizard/pandas-plus', 'pr', 4, 'data_wizard', 'Merged, thanks!'),
('backend_hero/orm-helper', 'issue', 20, 'backend_hero', 'I agree with this.'),
('github_bot_01/notifier', 'pr', 2, 'github_bot_01', 'Tests passed.'),
('python_fan/script-utils', 'issue', 4, 'python_fan', 'Closing as fixed.'),
('bob_builder/terraform-aws', 'issue', 8, 'bob_builder', 'Next sprint.'),
('coder_zero/demo-app', 'issue', 2, 'coder_zero', 'Looks better now.'),
('linus_torvalds/linux', 'pr', 2, 'linus_torvalds', 'Merged manually.');

-- 16. lab_stars (星星)
INSERT INTO lab_stars (username, repo_path) VALUES
('coder_zero', 'linus_torvalds/linux'),
('python_fan', 'linus_torvalds/linux'),
('tiangolo', 'linus_torvalds/linux'),
('linus_torvalds', 'tiangolo/fastapi'),
('coder_zero', 'tiangolo/fastapi'),
('alice_wonder', 'tiangolo/fastapi'),
('bob_builder', 'giant_corp/secret-engine'),
('data_wizard', 'alice_wonder/scanner'),
('backend_hero', 'bob_builder/terraform-aws'),
('python_fan', 'data_wizard/pandas-plus');

-- 17. lab_follows (粉丝)
INSERT INTO lab_follows (follower, following) VALUES
('coder_zero', 'linus_torvalds'),
('tiangolo', 'linus_torvalds'),
('python_fan', 'tiangolo'),
('alice_wonder', 'tiangolo'),
('bob_builder', 'alice_wonder'),
('data_wizard', 'bob_builder'),
('backend_hero', 'data_wizard'),
('linus_torvalds', 'coder_zero'),
('github_bot_01', 'linus_torvalds'),
('coder_zero', 'tiangolo');

-- 18. lab_repo_secrets (密钥)
INSERT INTO lab_repo_secrets (repo_path, secret_name, secret_value) VALUES
('giant_corp/secret-engine', 'AWS_KEY', 'enc_val_1'),
('alice_wonder/scanner', 'API_TOKEN', 'enc_val_2'),
('bob_builder/terraform-aws', 'K8S_CERT', 'enc_val_3'),
('linus_torvalds/linux', 'CI_AUTH', 'enc_val_4'),
('tiangolo/fastapi', 'PYPI_TOKEN', 'enc_val_5'),
('coder_zero/demo-app', 'DB_PASSWORD', 'enc_val_6'),
('data_wizard/pandas-plus', 'DOCKER_USER', 'enc_val_7'),
('backend_hero/orm-helper', 'SLACK_URL', 'enc_val_8'),
('github_bot_01/notifier', 'SMTP_PASS', 'enc_val_9'),
('python_fan/script-utils', 'FTP_HOST', 'enc_val_10');

-- 19. lab_webhooks (钩子)
INSERT INTO lab_webhooks (repo_path, target_url, event_type) VALUES
('linus_torvalds/linux', 'https://notify.kernel.org', 'push'),
('tiangolo/fastapi', 'https://discord.com/api/webhooks', 'pull_request'),
('alice_wonder/scanner', 'https://security.webhook.io', 'issue'),
('bob_builder/terraform-aws', 'https://jenkins.cloud.com', 'push'),
('giant_corp/secret-engine', 'https://internal.audit.corp', 'all'),
('coder_zero/demo-app', 'https://vercel.com/deploy', 'push'),
('data_wizard/pandas-plus', 'https://circleci.com', 'push'),
('backend_hero/orm-helper', 'https://github-actions.com', 'all'),
('github_bot_01/notifier', 'https://slack.com/hook', 'push'),
('python_fan/script-utils', 'https://py-alerts.com', 'issue');

-- 20. lab_audit_logs (审计日志)
INSERT INTO lab_audit_logs (operator, action, target) VALUES
('linus_torvalds', 'CREATE_REPO', 'linus_torvalds/linux'),
('tiangolo', 'DELETE_BRANCH', 'dev'),
('alice_wonder', 'ADD_COLLABORATOR', 'bob_builder'),
('tech_giant_org', 'UPDATE_SECRET', 'AWS_KEY'),
('coder_zero', 'MERGE_PR', 'pr-3'),
('backend_hero', 'CREATE_ISSUE', 'SQL slow'),
('bob_builder', 'STAR_REPO', 'linux'),
('data_wizard', 'FOLLOW_USER', 'bob_builder'),
('python_fan', 'POST_COMMENT', 'fastapi-101'),
('github_bot_01', 'TRIGGER_CI', 'scanner-build');

SET FOREIGN_KEY_CHECKS = 1; -- 重新开启外键约束