-- ==========================================
-- 为 lab_commits 和 lab_file_changes 插入高关联数据
-- 基于 insert.sql 中的现有数据创建提交记录
-- ==========================================

USE github_lab;
SET FOREIGN_KEY_CHECKS = 0;

-- 11. lab_commits (提交记录)
-- 为每个仓库创建提交，关联到分支、用户和 Issues/PRs
INSERT INTO lab_commits (repo_path, branch_name, commit_sha, author, message, created_at, parent_sha) VALUES
-- linus_torvalds/linux 仓库的提交
('linus_torvalds/linux', 'main', 'a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0', 'linus_torvalds', 'Initial kernel implementation', '2024-01-15 10:00:00', NULL),
('linus_torvalds/linux', 'main', 'b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1', 'coder_zero', 'Fix memory leak in driver (fixes #1)', '2024-01-16 14:30:00', 'a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0'),
('linus_torvalds/linux', 'v6.0-rc', 'c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2', 'linus_torvalds', 'Release candidate v6.0', '2024-01-17 09:15:00', 'b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1'),
('linus_torvalds/linux', 'main', 'd4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3', 'coder_zero', 'Merge driver update (PR #2)', '2024-01-18 16:45:00', 'b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1'),

-- tiangolo/fastapi 仓库的提交
('tiangolo/fastapi', 'master', 'e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4', 'tiangolo', 'Add Pydantic v2 support', '2024-01-20 11:00:00', NULL),
('tiangolo/fastapi', 'dev', 'f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5', 'python_fan', 'Fix request timeout error (fixes #101)', '2024-01-21 15:20:00', 'e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4'),
('tiangolo/fastapi', 'master', 'g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6', 'tiangolo', 'Update documentation', '2024-01-22 10:30:00', 'e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4'),

-- giant_corp/secret-engine 仓库的提交
('giant_corp/secret-engine', 'main', 'h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7', 'tech_giant_org', 'Initial secret engine implementation', '2024-01-10 08:00:00', NULL),
('giant_corp/secret-engine', 'main', 'i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8', 'backend_hero', 'Optimize encryption performance (fixes #5)', '2024-01-12 13:15:00', 'h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7'),

-- coder_zero/demo-app 仓库的提交
('coder_zero/demo-app', 'main', 'j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9', 'coder_zero', 'Initial demo application', '2024-01-25 12:00:00', NULL),
('coder_zero/demo-app', 'main', 'k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0', 'linus_torvalds', 'Update color scheme (fixes #2)', '2024-01-26 14:00:00', 'j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9'),
('coder_zero/demo-app', 'main', 'l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1', 'coder_zero', 'UI improvements (PR #3)', '2024-01-27 16:30:00', 'k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0'),

-- alice_wonder/scanner 仓库的提交
('alice_wonder/scanner', 'main', 'm3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2', 'alice_wonder', 'Initial vulnerability scanner', '2024-01-18 09:00:00', NULL),
('alice_wonder/scanner', 'patch-1', 'n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3', 'bob_builder', 'Fix false positive in SQLi detection (fixes #12)', '2024-01-19 11:45:00', 'm3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2'),
('alice_wonder/scanner', 'main', 'o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4', 'alice_wonder', 'Merge SQLi fix (PR #13)', '2024-01-20 10:00:00', 'm3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2'),

-- bob_builder/terraform-aws 仓库的提交
('bob_builder/terraform-aws', 'main', 'p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5', 'bob_builder', 'Initial Terraform AWS modules', '2024-01-22 08:00:00', NULL),
('bob_builder/terraform-aws', 'main', 'q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6', 'data_wizard', 'Add Azure support proposal (related to #8)', '2024-01-23 15:00:00', 'p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5'),

-- data_wizard/pandas-plus 仓库的提交
('data_wizard/pandas-plus', 'main', 'r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7', 'data_wizard', 'Initial pandas utilities', '2024-01-24 10:00:00', NULL),
('data_wizard/pandas-plus', 'fix-null', 's9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8', 'tiangolo', 'Fix import error (fixes #3)', '2024-01-25 14:20:00', 'r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7'),
('data_wizard/pandas-plus', 'main', 't0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9', 'data_wizard', 'Merge import fix (PR #4)', '2024-01-26 11:00:00', 'r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7'),

-- backend_hero/orm-helper 仓库的提交
('backend_hero/orm-helper', 'main', 'u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0', 'backend_hero', 'Initial ORM helper library', '2024-01-27 09:00:00', NULL),
('backend_hero/orm-helper', 'main', 'v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1', 'coder_zero', 'Add SQLite support (fixes #20)', '2024-01-28 13:30:00', 'u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0'),

-- github_bot_01/notifier 仓库的提交
('github_bot_01/notifier', 'main', 'w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2', 'github_bot_01', 'Initial webhook notifier', '2024-01-29 08:00:00', NULL),
('github_bot_01/notifier', 'main', 'x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3', 'alice_wonder', 'Fix webhook failing issue (fixes #1)', '2024-01-30 10:15:00', 'w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2'),
('github_bot_01/notifier', 'main', 'y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4', 'github_bot_01', 'Merge bug fix (PR #2)', '2024-01-31 09:00:00', 'w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2'),

-- python_fan/script-utils 仓库的提交
('python_fan/script-utils', 'main', 'z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4s5', 'python_fan', 'Initial script utilities', '2024-02-01 11:00:00', NULL),
('python_fan/script-utils', 'main', 'a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4s5t6', 'backend_hero', 'Fix script hang issue (fixes #4)', '2024-02-02 14:00:00', 'z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4s5'),
('python_fan/script-utils', 'main', 'b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4s5t6u7', 'python_fan', 'Performance improvements (PR #5)', '2024-02-03 10:30:00', 'a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4s5t6');

-- 12. lab_file_changes (文件变更记录)
-- 为每个提交创建相关的文件变更（使用子查询关联 commit_id）
INSERT INTO lab_file_changes (commit_id, file_path, change_type, file_content) VALUES
-- linus_torvalds/linux 仓库的文件变更
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0'), 'kernel/main.c', 'added', '#include <linux/kernel.h>\n#include <linux/module.h>\n\nint main(void) {\n    printk("Linux kernel starting...");\n    return 0;\n}'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1'), 'drivers/memory.c', 'modified', '// Fixed memory leak in driver\nvoid cleanup_memory() {\n    kfree(ptr);\n    ptr = NULL;\n}'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1'), 'drivers/memory.h', 'modified', '// Updated header for memory leak fix'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2'), 'Makefile', 'modified', 'VERSION=6.0-rc'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'd4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3'), 'drivers/memory.c', 'modified', '// Merged driver update from PR #2'),

-- tiangolo/fastapi 仓库的文件变更
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4'), 'fastapi/__init__.py', 'added', 'from fastapi import FastAPI\n\napp = FastAPI()'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5'), 'fastapi/routing.py', 'modified', '# Fixed request timeout error\nasync def handle_request():\n    await asyncio.sleep(0.1)  # Reduced timeout'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5'), 'tests/test_timeout.py', 'added', 'def test_timeout_fix():\n    assert True'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6'), 'docs/index.md', 'modified', '# FastAPI Documentation\nUpdated for v0.103.0'),

-- giant_corp/secret-engine 仓库的文件变更
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7'), 'src/engine.py', 'added', 'class SecretEngine:\n    def encrypt(self, data):\n        return encrypted_data'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8'), 'src/engine.py', 'modified', 'class SecretEngine:\n    def encrypt(self, data):\n        # Optimized encryption\n        return fast_encrypt(data)'),

-- coder_zero/demo-app 仓库的文件变更
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9'), 'app.py', 'added', 'from flask import Flask\n\napp = Flask(__name__)\n\n@app.route("/")\ndef hello():\n    return "Hello World"'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0'), 'static/css/style.css', 'modified', 'body {\n    background-color: #0d1117;\n    color: #c9d1d9;\n}'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0'), 'templates/index.html', 'modified', '<div class="container">Updated color scheme</div>'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1'), 'app.py', 'modified', '# UI improvements from PR #3'),

-- alice_wonder/scanner 仓库的文件变更
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'm3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2'), 'scanner/main.py', 'added', 'import requests\n\ndef scan_vulnerabilities(url):\n    return scan_results'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3'), 'scanner/sqli_detector.py', 'modified', 'def detect_sqli(query):\n    # Fixed false positive\n    if safe_pattern.match(query):\n        return False\n    return True'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4'), 'scanner/main.py', 'modified', '# Merged SQLi fix from PR #13'),

-- bob_builder/terraform-aws 仓库的文件变更
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5'), 'modules/ec2/main.tf', 'added', 'resource "aws_instance" "main" {\n    ami = "ami-12345"\n}'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6'), 'modules/azure/main.tf', 'added', '# Azure support proposal\nresource "azurerm_vm" "main" {\n    # Azure configuration\n}'),

-- data_wizard/pandas-plus 仓库的文件变更
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7'), 'pandas_plus/__init__.py', 'added', 'import pandas as pd\nfrom .utils import *'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 's9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8'), 'pandas_plus/utils.py', 'modified', '# Fixed import error\nfrom pandas import DataFrame\nimport numpy as np'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 't0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9'), 'pandas_plus/__init__.py', 'modified', '# Merged import fix from PR #4'),

-- backend_hero/orm-helper 仓库的文件变更
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0'), 'orm_helper/__init__.py', 'added', 'from .base import BaseORM\nfrom .query import Query'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1'), 'orm_helper/sqlite.py', 'added', 'class SQLiteORM(BaseORM):\n    def connect(self):\n        return sqlite3.connect(self.db_path)'),

-- github_bot_01/notifier 仓库的文件变更
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2'), 'notifier/webhook.py', 'added', 'import requests\n\ndef send_webhook(url, data):\n    requests.post(url, json=data)'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3'), 'notifier/webhook.py', 'modified', 'def send_webhook(url, data):\n    # Fixed webhook failing\n    try:\n        response = requests.post(url, json=data, timeout=10)\n        return response.status_code == 200\n    except:\n        return False'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4'), 'notifier/webhook.py', 'modified', '# Merged bug fix from PR #2'),

-- python_fan/script-utils 仓库的文件变更
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4s5'), 'scripts/utils.py', 'added', 'import os\nimport sys\n\ndef run_script(cmd):\n    os.system(cmd)'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4s5t6'), 'scripts/utils.py', 'modified', 'def run_script(cmd):\n    # Fixed script hang\n    import subprocess\n    return subprocess.run(cmd, timeout=30)'),
((SELECT commit_id FROM lab_commits WHERE commit_sha = 'b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4s5t6u7'), 'scripts/performance.py', 'added', '# Performance improvements from PR #5');

-- 更新 lab_branches 表的 last_commit_sha（关联到最新的提交）
UPDATE lab_branches SET last_commit_sha = 'd4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3' WHERE repo_path = 'linus_torvalds/linux' AND branch_name = 'main';
UPDATE lab_branches SET last_commit_sha = 'c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2' WHERE repo_path = 'linus_torvalds/linux' AND branch_name = 'v6.0-rc';
UPDATE lab_branches SET last_commit_sha = 'g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6' WHERE repo_path = 'tiangolo/fastapi' AND branch_name = 'master';
UPDATE lab_branches SET last_commit_sha = 'f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5' WHERE repo_path = 'tiangolo/fastapi' AND branch_name = 'dev';
UPDATE lab_branches SET last_commit_sha = 'i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8' WHERE repo_path = 'giant_corp/secret-engine' AND branch_name = 'main';
UPDATE lab_branches SET last_commit_sha = 'l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1' WHERE repo_path = 'coder_zero/demo-app' AND branch_name = 'main';
UPDATE lab_branches SET last_commit_sha = 'o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4' WHERE repo_path = 'alice_wonder/scanner' AND branch_name = 'main';
UPDATE lab_branches SET last_commit_sha = 'n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3' WHERE repo_path = 'alice_wonder/scanner' AND branch_name = 'patch-1';
UPDATE lab_branches SET last_commit_sha = 'q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6' WHERE repo_path = 'bob_builder/terraform-aws' AND branch_name = 'main';
UPDATE lab_branches SET last_commit_sha = 't0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9' WHERE repo_path = 'data_wizard/pandas-plus' AND branch_name = 'main';
UPDATE lab_branches SET last_commit_sha = 's9t0u1v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8' WHERE repo_path = 'data_wizard/pandas-plus' AND branch_name = 'fix-null';
UPDATE lab_branches SET last_commit_sha = 'v2w3x4y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1' WHERE repo_path = 'backend_hero/orm-helper' AND branch_name = 'main';
UPDATE lab_branches SET last_commit_sha = 'y5z6a7b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4' WHERE repo_path = 'github_bot_01/notifier' AND branch_name = 'main';
UPDATE lab_branches SET last_commit_sha = 'b8c9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4s5t6u7' WHERE repo_path = 'python_fan/script-utils' AND branch_name = 'main';

SET FOREIGN_KEY_CHECKS = 1;

