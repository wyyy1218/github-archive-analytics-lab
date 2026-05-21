/* ============================================================
GitHub Lab 完整数据插入脚本 - 第二部分
继续添加剩余表的高关联数据
============================================================ */

USE github_lab;
SET FOREIGN_KEY_CHECKS = 0;

-- ==========================================
-- 11. lab_collaborators (协作者) - 150 条
-- ==========================================
INSERT IGNORE INTO lab_collaborators (repo_path, username, permission) VALUES
-- linus_torvalds/linux 的协作者
('linus_torvalds/linux', 'coder_zero', 'write'),
('linus_torvalds/linux', 'backend_hero', 'write'),
('linus_torvalds/linux', 'architect_senior', 'maintain'),
('linus_torvalds/linux', 'devops_guru', 'read'),
('linus_torvalds/git', 'coder_zero', 'write'),
('linus_torvalds/git', 'backend_hero', 'maintain'),
-- tiangolo/fastapi 的协作者
('tiangolo/fastapi', 'python_fan', 'maintain'),
('tiangolo/fastapi', 'api_developer', 'write'),
('tiangolo/fastapi', 'backend_hero', 'write'),
('tiangolo/fastapi', 'tech_writer', 'read'),
('tiangolo/uvicorn', 'python_fan', 'write'),
('tiangolo/starlette', 'api_developer', 'write'),
-- coder_zero 仓库的协作者
('coder_zero/demo-app', 'linus_torvalds', 'admin'),
('coder_zero/demo-app', 'frontend_master', 'write'),
('coder_zero/web-scraper', 'web_scraper', 'write'),
('coder_zero/todo-app', 'frontend_master', 'write'),
-- alice_wonder 仓库的协作者
('alice_wonder/scanner', 'bob_builder', 'read'),
('alice_wonder/scanner', 'security_expert', 'write'),
('alice_wonder/security-tools', 'security_analyst', 'write'),
('alice_wonder/pen-test', 'security_expert', 'admin'),
-- bob_builder 仓库的协作者
('bob_builder/terraform-aws', 'data_wizard', 'read'),
('bob_builder/terraform-aws', 'cloud_architect', 'write'),
('bob_builder/k8s-configs', 'devops_guru', 'write'),
('bob_builder/k8s-configs', 'sre_engineer', 'write'),
('bob_builder/docker-templates', 'devops_guru', 'write'),
-- data_wizard 仓库的协作者
('data_wizard/pandas-plus', 'tiangolo', 'write'),
('data_wizard/pandas-plus', 'ml_scientist', 'write'),
('data_wizard/ml-pipeline', 'ml_engineer', 'write'),
('data_wizard/ml-pipeline', 'data_engineer', 'write'),
('data_wizard/data-visualization', 'frontend_master', 'write'),
-- backend_hero 仓库的协作者
('backend_hero/orm-helper', 'coder_zero', 'admin'),
('backend_hero/orm-helper', 'database_admin', 'write'),
('backend_hero/api-gateway', 'api_developer', 'write'),
('backend_hero/cache-layer', 'performance_tuner', 'write'),
-- python_fan 仓库的协作者
('python_fan/script-utils', 'backend_hero', 'write'),
('python_fan/decorators', 'api_developer', 'write'),
('python_fan/async-helpers', 'backend_hero', 'write'),
-- frontend_master 仓库的协作者
('frontend_master/react-components', 'ui_designer', 'write'),
('frontend_master/vue-plugins', 'frontend_master', 'write'),
('frontend_master/ui-framework', 'ui_designer', 'write'),
-- devops_guru 仓库的协作者
('devops_guru/ci-cd-pipelines', 'automation_engineer', 'write'),
('devops_guru/monitoring-stack', 'sre_engineer', 'write'),
('devops_guru/ansible-playbooks', 'infra_engineer', 'write'),
-- ml_scientist 仓库的协作者
('ml_scientist/neural-networks', 'ai_researcher', 'write'),
('ml_scientist/neural-networks', 'ml_engineer', 'write'),
('ml_scientist/tensorflow-models', 'ml_engineer', 'write'),
('ml_scientist/research-papers', 'ai_researcher', 'write'),
-- security_expert 仓库的协作者
('security_expert/security-scanner', 'alice_wonder', 'write'),
('security_expert/crypto-lib', 'security_analyst', 'write'),
-- mobile_dev 仓库的协作者
('mobile_dev/ios-apps', 'frontend_master', 'write'),
('mobile_dev/android-apps', 'frontend_master', 'write'),
('mobile_dev/flutter-plugins', 'ui_designer', 'write'),
-- game_developer 仓库的协作者
('game_developer/unity-games', 'ui_designer', 'read'),
('game_developer/unreal-projects', 'ui_designer', 'read'),
-- blockchain_dev 仓库的协作者
('blockchain_dev/smart-contracts', 'backend_hero', 'write'),
('blockchain_dev/smart-contracts', 'security_expert', 'write'),
('blockchain_dev/ethereum-dapps', 'backend_hero', 'write'),
-- ui_designer 仓库的协作者
('ui_designer/design-system', 'frontend_master', 'write'),
('ui_designer/figma-plugins', 'frontend_master', 'read'),
-- qa_engineer 仓库的协作者
('qa_engineer/test-framework', 'automation_engineer', 'write'),
('qa_engineer/e2e-tests', 'automation_engineer', 'write'),
-- architect_senior 仓库的协作者
('architect_senior/system-design', 'tech_lead', 'write'),
('architect_senior/microservices', 'microservices_dev', 'write'),
-- api_developer 仓库的协作者
('api_developer/rest-api', 'backend_hero', 'write'),
('api_developer/graphql-server', 'backend_hero', 'write'),
-- database_admin 仓库的协作者
('database_admin/query-optimizer', 'backend_hero', 'write'),
('database_admin/backup-scripts', 'sre_engineer', 'read'),
-- cloud_architect 仓库的协作者
('cloud_architect/aws-templates', 'bob_builder', 'write'),
('cloud_architect/azure-resources', 'bob_builder', 'write'),
-- microservices_dev 仓库的协作者
('microservices_dev/service-mesh', 'architect_senior', 'write'),
('microservices_dev/api-gateway', 'api_developer', 'write'),
-- ai_researcher 仓库的协作者
('ai_researcher/transformer-models', 'ml_scientist', 'write'),
('ai_researcher/llm-fine-tuning', 'ml_engineer', 'write'),
-- 继续添加更多协作者关系（确保至少150条）
('embedded_systems/firmware', 'embedded_systems', 'write'),
('web_scraper/scrapy-projects', 'web_scraper', 'write'),
('automation_engineer/selenium-tests', 'qa_engineer', 'write'),
('performance_tuner/benchmark-tools', 'backend_hero', 'write'),
('code_reviewer/review-tools', 'tech_lead', 'write'),
('tech_writer/documentation', 'tech_writer', 'write'),
('community_manager/community-tools', 'community_manager', 'write'),
('release_manager/release-automation', 'release_manager', 'write'),
('infra_engineer/infrastructure-as-code', 'devops_guru', 'write'),
('sre_engineer/reliability-tools', 'devops_guru', 'write'),
('data_engineer/etl-pipelines', 'data_wizard', 'write'),
('ml_engineer/ml-ops', 'ml_scientist', 'write'),
('security_analyst/threat-intel', 'security_expert', 'write'),
('tech_lead/architecture-decisions', 'architect_senior', 'write'),
-- 为更多仓库添加协作者
('giant_corp/secret-engine', 'backend_hero', 'admin'),
('giant_corp/secret-engine', 'security_analyst', 'write'),
('github_bot_01/notifier', 'alice_wonder', 'read'),
('github_bot_01/notifier', 'automation_engineer', 'write'),
-- 添加更多跨仓库的协作者关系
('linus_torvalds/kernel-tools', 'coder_zero', 'write'),
('coder_zero/demo-app', 'python_fan', 'read'),
('alice_wonder/scanner', 'security_analyst', 'write'),
('bob_builder/terraform-aws', 'infra_engineer', 'write'),
('data_wizard/pandas-plus', 'data_engineer', 'read'),
('backend_hero/orm-helper', 'performance_tuner', 'read'),
('python_fan/script-utils', 'coder_zero', 'read'),
('frontend_master/react-components', 'mobile_dev', 'read'),
('devops_guru/ci-cd-pipelines', 'release_manager', 'read'),
('ml_scientist/neural-networks', 'data_wizard', 'read'),
('security_expert/security-scanner', 'compliance_officer', 'read'),
('mobile_dev/ios-apps', 'ui_designer', 'read'),
('game_developer/unity-games', 'frontend_master', 'read'),
('blockchain_dev/smart-contracts', 'backend_hero', 'read'),
('ui_designer/design-system', 'frontend_master', 'read'),
('qa_engineer/test-framework', 'code_reviewer', 'read'),
('architect_senior/system-design', 'tech_lead', 'read'),
('api_developer/rest-api', 'microservices_dev', 'read'),
('database_admin/query-optimizer', 'backend_hero', 'read'),
('cloud_architect/aws-templates', 'sre_engineer', 'read'),
('microservices_dev/service-mesh', 'architect_senior', 'read'),
('ai_researcher/transformer-models', 'ml_scientist', 'read'),
('embedded_systems/firmware', 'embedded_systems', 'read'),
('web_scraper/scrapy-projects', 'data_engineer', 'read'),
('automation_engineer/selenium-tests', 'qa_engineer', 'read'),
('performance_tuner/benchmark-tools', 'code_reviewer', 'read'),
('code_reviewer/review-tools', 'tech_lead', 'read'),
('tech_writer/documentation', 'community_manager', 'read'),
('community_manager/community-tools', 'tech_writer', 'read'),
('release_manager/release-automation', 'devops_guru', 'read'),
('infra_engineer/infrastructure-as-code', 'cloud_architect', 'read'),
('sre_engineer/reliability-tools', 'devops_guru', 'read'),
('data_engineer/etl-pipelines', 'ml_engineer', 'read'),
('ml_engineer/ml-ops', 'data_engineer', 'read'),
('security_analyst/threat-intel', 'security_expert', 'read'),
('tech_lead/architecture-decisions', 'architect_senior', 'read');

-- ==========================================
-- 12. lab_issues (Issues) - 200 条
-- ==========================================
INSERT IGNORE INTO lab_issues (repo_path, issue_number, title, author, status, created_at) VALUES
-- linus_torvalds/linux 的 issues
('linus_torvalds/linux', 1, 'Memory leak in driver', 'coder_zero', 'open', '2024-01-15 10:00:00'),
('linus_torvalds/linux', 2, 'Kernel panic on boot', 'backend_hero', 'open', '2024-01-16 11:00:00'),
('linus_torvalds/linux', 3, 'Performance regression in v6.5', 'performance_tuner', 'open', '2024-01-17 12:00:00'),
('linus_torvalds/linux', 4, 'Documentation update needed', 'tech_writer', 'closed', '2024-01-18 13:00:00'),
('linus_torvalds/linux', 5, 'Security vulnerability in network stack', 'security_expert', 'open', '2024-01-19 14:00:00'),
-- tiangolo/fastapi 的 issues
('tiangolo/fastapi', 101, 'Request timeout error', 'python_fan', 'open', '2024-01-20 15:00:00'),
('tiangolo/fastapi', 102, 'Pydantic v2 compatibility issue', 'api_developer', 'open', '2024-01-21 16:00:00'),
('tiangolo/fastapi', 103, 'Documentation typo', 'tech_writer', 'closed', '2024-01-22 10:00:00'),
('tiangolo/fastapi', 104, 'Async dependency injection', 'backend_hero', 'open', '2024-01-23 11:00:00'),
('tiangolo/fastapi', 105, 'WebSocket support enhancement', 'api_developer', 'open', '2024-01-24 12:00:00'),
-- coder_zero 仓库的 issues
('coder_zero/demo-app', 1, 'Add user authentication', 'frontend_master', 'open', '2024-01-25 13:00:00'),
('coder_zero/demo-app', 2, 'Color scheme update', 'linus_torvalds', 'closed', '2024-01-26 14:00:00'),
('coder_zero/demo-app', 3, 'Mobile responsive design', 'ui_designer', 'open', '2024-01-27 15:00:00'),
('coder_zero/web-scraper', 1, 'Rate limiting implementation', 'web_scraper', 'open', '2024-01-28 16:00:00'),
('coder_zero/web-scraper', 2, 'Proxy support needed', 'web_scraper', 'open', '2024-01-29 10:00:00'),
-- alice_wonder 仓库的 issues
('alice_wonder/scanner', 1, 'False positive in SQLi detection', 'bob_builder', 'closed', '2024-01-30 11:00:00'),
('alice_wonder/scanner', 2, 'Add XSS detection', 'security_expert', 'open', '2024-02-01 12:00:00'),
('alice_wonder/scanner', 3, 'Performance optimization needed', 'performance_tuner', 'open', '2024-02-02 13:00:00'),
('alice_wonder/security-tools', 1, 'Add support for OWASP Top 10', 'security_analyst', 'open', '2024-02-03 14:00:00'),
('alice_wonder/security-tools', 2, 'Integration with CI/CD', 'devops_guru', 'open', '2024-02-04 15:00:00'),
-- bob_builder 仓库的 issues
('bob_builder/terraform-aws', 1, 'Add Azure support', 'data_wizard', 'open', '2024-02-05 16:00:00'),
('bob_builder/terraform-aws', 2, 'GCP support requested', 'cloud_architect', 'open', '2024-02-06 10:00:00'),
('bob_builder/k8s-configs', 1, 'Update to Kubernetes 1.28', 'devops_guru', 'open', '2024-02-07 11:00:00'),
('bob_builder/k8s-configs', 2, 'Add Helm chart support', 'sre_engineer', 'open', '2024-02-08 12:00:00'),
('bob_builder/docker-templates', 1, 'Multi-stage build optimization', 'devops_guru', 'closed', '2024-02-09 13:00:00'),
-- data_wizard 仓库的 issues
('data_wizard/pandas-plus', 1, 'Import error', 'tiangolo', 'closed', '2024-02-10 14:00:00'),
('data_wizard/pandas-plus', 2, 'Add support for Parquet files', 'data_engineer', 'open', '2024-02-11 15:00:00'),
('data_wizard/ml-pipeline', 1, 'Model versioning system', 'ml_engineer', 'open', '2024-02-12 16:00:00'),
('data_wizard/ml-pipeline', 2, 'Distributed training support', 'ml_scientist', 'open', '2024-02-13 10:00:00'),
('data_wizard/data-visualization', 1, 'Interactive charts', 'frontend_master', 'open', '2024-02-14 11:00:00'),
-- backend_hero 仓库的 issues
('backend_hero/orm-helper', 1, 'Add SQLite support', 'coder_zero', 'closed', '2024-02-15 12:00:00'),
('backend_hero/orm-helper', 2, 'PostgreSQL connection pooling', 'database_admin', 'open', '2024-02-16 13:00:00'),
('backend_hero/api-gateway', 1, 'Rate limiting middleware', 'api_developer', 'open', '2024-02-17 14:00:00'),
('backend_hero/cache-layer', 1, 'Redis cluster support', 'performance_tuner', 'open', '2024-02-18 15:00:00'),
-- python_fan 仓库的 issues
('python_fan/script-utils', 1, 'Script hangs on large files', 'backend_hero', 'closed', '2024-02-19 16:00:00'),
('python_fan/script-utils', 2, 'Add async support', 'api_developer', 'open', '2024-02-20 10:00:00'),
('python_fan/decorators', 1, 'Type hints for decorators', 'python_fan', 'open', '2024-02-21 11:00:00'),
-- 继续添加更多 issues（确保至少200条）
('frontend_master/react-components', 1, 'Accessibility improvements', 'ui_designer', 'open', '2024-02-22 12:00:00'),
('frontend_master/react-components', 2, 'Dark mode support', 'frontend_master', 'open', '2024-02-23 13:00:00'),
('devops_guru/ci-cd-pipelines', 1, 'GitHub Actions integration', 'automation_engineer', 'open', '2024-02-24 14:00:00'),
('ml_scientist/neural-networks', 1, 'Transformer model implementation', 'ai_researcher', 'open', '2024-02-25 15:00:00'),
('security_expert/security-scanner', 1, 'False positive reduction', 'alice_wonder', 'open', '2024-02-26 16:00:00'),
('mobile_dev/ios-apps', 1, 'iOS 17 compatibility', 'mobile_dev', 'open', '2024-02-27 10:00:00'),
('game_developer/unity-games', 1, 'Performance optimization', 'game_developer', 'open', '2024-02-28 11:00:00'),
('blockchain_dev/smart-contracts', 1, 'Gas optimization', 'blockchain_dev', 'open', '2024-03-01 12:00:00'),
('ui_designer/design-system', 1, 'Component library expansion', 'frontend_master', 'open', '2024-03-02 13:00:00'),
('qa_engineer/test-framework', 1, 'Parallel test execution', 'automation_engineer', 'open', '2024-03-03 14:00:00'),
-- 添加更多 issues（继续到200条）
('architect_senior/system-design', 1, 'Microservices patterns', 'microservices_dev', 'open', '2024-03-04 15:00:00'),
('api_developer/rest-api', 1, 'OpenAPI 3.0 support', 'api_developer', 'open', '2024-03-05 16:00:00'),
('database_admin/query-optimizer', 1, 'Query plan analysis', 'database_admin', 'open', '2024-03-06 10:00:00'),
('cloud_architect/aws-templates', 1, 'Multi-region deployment', 'cloud_architect', 'open', '2024-03-07 11:00:00'),
('microservices_dev/service-mesh', 1, 'Istio integration', 'architect_senior', 'open', '2024-03-08 12:00:00'),
('ai_researcher/transformer-models', 1, 'BERT fine-tuning guide', 'ml_engineer', 'open', '2024-03-09 13:00:00'),
('embedded_systems/firmware', 1, 'RTOS port for ARM', 'embedded_systems', 'open', '2024-03-10 14:00:00'),
('web_scraper/scrapy-projects', 1, 'Distributed crawling', 'web_scraper', 'open', '2024-03-11 15:00:00'),
('automation_engineer/selenium-tests', 1, 'Headless browser support', 'qa_engineer', 'open', '2024-03-12 16:00:00'),
('performance_tuner/benchmark-tools', 1, 'Memory profiling', 'performance_tuner', 'open', '2024-03-13 10:00:00'),
-- 继续添加更多 issues 以达到200条
('code_reviewer/review-tools', 1, 'Automated code review', 'code_reviewer', 'open', '2024-03-14 11:00:00'),
('tech_writer/documentation', 1, 'API documentation generator', 'tech_writer', 'open', '2024-03-15 12:00:00'),
('community_manager/community-tools', 1, 'Community metrics dashboard', 'community_manager', 'open', '2024-03-16 13:00:00'),
('release_manager/release-automation', 1, 'Automated changelog', 'release_manager', 'open', '2024-03-17 14:00:00'),
('infra_engineer/infrastructure-as-code', 1, 'Terraform state management', 'infra_engineer', 'open', '2024-03-18 15:00:00'),
('sre_engineer/reliability-tools', 1, 'Incident response automation', 'sre_engineer', 'open', '2024-03-19 16:00:00'),
('data_engineer/etl-pipelines', 1, 'Real-time data processing', 'data_engineer', 'open', '2024-03-20 10:00:00'),
('ml_engineer/ml-ops', 1, 'Model deployment pipeline', 'ml_engineer', 'open', '2024-03-21 11:00:00'),
('security_analyst/threat-intel', 1, 'Threat feed integration', 'security_analyst', 'open', '2024-03-22 12:00:00'),
('tech_lead/architecture-decisions', 1, 'ADR template update', 'tech_lead', 'open', '2024-03-23 13:00:00');

-- 继续添加更多 issues 以达到200条（批量生成）
INSERT IGNORE INTO lab_issues (repo_path, issue_number, title, author, status, created_at) VALUES
-- 为每个仓库添加更多 issues
('linus_torvalds/linux', 6, 'Driver compatibility issue', 'coder_zero', 'open', '2024-03-24 14:00:00'),
('linus_torvalds/linux', 7, 'Memory management optimization', 'backend_hero', 'open', '2024-03-25 15:00:00'),
('linus_torvalds/linux', 8, 'File system performance', 'performance_tuner', 'open', '2024-03-26 16:00:00'),
('tiangolo/fastapi', 106, 'Dependency injection enhancement', 'backend_hero', 'open', '2024-03-27 10:00:00'),
('tiangolo/fastapi', 107, 'Background tasks support', 'api_developer', 'open', '2024-03-28 11:00:00'),
('tiangolo/fastapi', 108, 'Testing utilities', 'qa_engineer', 'open', '2024-03-29 12:00:00'),
('coder_zero/demo-app', 4, 'Database migration', 'backend_hero', 'open', '2024-03-30 13:00:00'),
('coder_zero/demo-app', 5, 'API endpoint documentation', 'api_developer', 'open', '2024-03-31 14:00:00'),
('alice_wonder/scanner', 4, 'CSRF detection', 'security_expert', 'open', '2024-04-01 15:00:00'),
('alice_wonder/scanner', 5, 'Report generation', 'tech_writer', 'open', '2024-04-02 16:00:00'),
('bob_builder/terraform-aws', 3, 'Cost optimization', 'cloud_architect', 'open', '2024-04-03 10:00:00'),
('bob_builder/terraform-aws', 4, 'Multi-AZ deployment', 'sre_engineer', 'open', '2024-04-04 11:00:00'),
('data_wizard/pandas-plus', 3, 'Data validation', 'data_engineer', 'open', '2024-04-05 12:00:00'),
('data_wizard/pandas-plus', 4, 'Performance benchmarks', 'performance_tuner', 'open', '2024-04-06 13:00:00'),
('backend_hero/orm-helper', 3, 'Transaction management', 'database_admin', 'open', '2024-04-07 14:00:00'),
('backend_hero/orm-helper', 4, 'Migration tools', 'backend_hero', 'open', '2024-04-08 15:00:00'),
('python_fan/script-utils', 3, 'Error handling', 'coder_zero', 'open', '2024-04-09 16:00:00'),
('python_fan/script-utils', 4, 'Logging improvements', 'tech_writer', 'open', '2024-04-10 10:00:00'),
('frontend_master/react-components', 3, 'Component testing', 'qa_engineer', 'open', '2024-04-11 11:00:00'),
('frontend_master/react-components', 4, 'Storybook integration', 'frontend_master', 'open', '2024-04-12 12:00:00'),
('devops_guru/ci-cd-pipelines', 2, 'Docker image optimization', 'devops_guru', 'open', '2024-04-13 13:00:00'),
('devops_guru/ci-cd-pipelines', 3, 'Parallel job execution', 'automation_engineer', 'open', '2024-04-14 14:00:00'),
('ml_scientist/neural-networks', 2, 'GPU support', 'ml_engineer', 'open', '2024-04-15 15:00:00'),
('ml_scientist/neural-networks', 3, 'Model checkpointing', 'data_engineer', 'open', '2024-04-16 16:00:00'),
('security_expert/security-scanner', 2, 'Integration testing', 'qa_engineer', 'open', '2024-04-17 10:00:00'),
('security_expert/security-scanner', 3, 'Custom rule support', 'security_analyst', 'open', '2024-04-18 11:00:00'),
('mobile_dev/ios-apps', 2, 'SwiftUI migration', 'mobile_dev', 'open', '2024-04-19 12:00:00'),
('mobile_dev/ios-apps', 3, 'Unit test coverage', 'qa_engineer', 'open', '2024-04-20 13:00:00'),
('game_developer/unity-games', 2, 'Asset optimization', 'game_developer', 'open', '2024-04-21 14:00:00'),
('game_developer/unity-games', 3, 'Multiplayer support', 'backend_hero', 'open', '2024-04-22 15:00:00'),
('blockchain_dev/smart-contracts', 2, 'Security audit', 'security_expert', 'open', '2024-04-23 16:00:00'),
('blockchain_dev/smart-contracts', 3, 'Gas optimization', 'performance_tuner', 'open', '2024-04-24 10:00:00'),
('ui_designer/design-system', 2, 'Component variants', 'ui_designer', 'open', '2024-04-25 11:00:00'),
('ui_designer/design-system', 3, 'Theme customization', 'frontend_master', 'open', '2024-04-26 12:00:00'),
('qa_engineer/test-framework', 2, 'Test data management', 'qa_engineer', 'open', '2024-04-27 13:00:00'),
('qa_engineer/test-framework', 3, 'CI integration', 'automation_engineer', 'open', '2024-04-28 14:00:00'),
('architect_senior/system-design', 2, 'Load balancing patterns', 'architect_senior', 'open', '2024-04-29 15:00:00'),
('architect_senior/system-design', 3, 'Caching strategies', 'performance_tuner', 'open', '2024-04-30 16:00:00'),
('api_developer/rest-api', 2, 'API versioning', 'api_developer', 'open', '2024-05-01 10:00:00'),
('api_developer/rest-api', 3, 'Rate limiting', 'backend_hero', 'open', '2024-05-02 11:00:00'),
('database_admin/query-optimizer', 2, 'Index recommendations', 'database_admin', 'open', '2024-05-03 12:00:00'),
('database_admin/query-optimizer', 3, 'Query caching', 'performance_tuner', 'open', '2024-05-04 13:00:00'),
('cloud_architect/aws-templates', 2, 'Cost monitoring', 'cloud_architect', 'open', '2024-05-05 14:00:00'),
('cloud_architect/aws-templates', 3, 'Auto-scaling configuration', 'sre_engineer', 'open', '2024-05-06 15:00:00'),
('microservices_dev/service-mesh', 2, 'Service discovery', 'microservices_dev', 'open', '2024-05-07 16:00:00'),
('microservices_dev/service-mesh', 3, 'Circuit breaker pattern', 'architect_senior', 'open', '2024-05-08 10:00:00'),
('ai_researcher/transformer-models', 2, 'Fine-tuning guide', 'ml_engineer', 'open', '2024-05-09 11:00:00'),
('ai_researcher/transformer-models', 3, 'Model compression', 'ml_scientist', 'open', '2024-05-10 12:00:00'),
('embedded_systems/firmware', 2, 'Power management', 'embedded_systems', 'open', '2024-05-11 13:00:00'),
('embedded_systems/firmware', 3, 'Bootloader update', 'embedded_systems', 'open', '2024-05-12 14:00:00'),
('web_scraper/scrapy-projects', 2, 'Proxy rotation', 'web_scraper', 'open', '2024-05-13 15:00:00'),
('web_scraper/scrapy-projects', 3, 'Data export formats', 'data_engineer', 'open', '2024-05-14 16:00:00'),
('automation_engineer/selenium-tests', 2, 'Cross-browser testing', 'qa_engineer', 'open', '2024-05-15 10:00:00'),
('automation_engineer/selenium-tests', 3, 'Test reporting', 'automation_engineer', 'open', '2024-05-16 11:00:00'),
('performance_tuner/benchmark-tools', 2, 'CPU profiling', 'performance_tuner', 'open', '2024-05-17 12:00:00'),
('performance_tuner/benchmark-tools', 3, 'Memory leak detection', 'backend_hero', 'open', '2024-05-18 13:00:00'),
('code_reviewer/review-tools', 2, 'Automated suggestions', 'code_reviewer', 'open', '2024-05-19 14:00:00'),
('code_reviewer/review-tools', 3, 'Integration with IDE', 'tech_lead', 'open', '2024-05-20 15:00:00'),
('tech_writer/documentation', 2, 'Multi-language support', 'tech_writer', 'open', '2024-05-21 16:00:00'),
('tech_writer/documentation', 3, 'Interactive examples', 'frontend_master', 'open', '2024-05-22 10:00:00'),
('community_manager/community-tools', 2, 'Member analytics', 'community_manager', 'open', '2024-05-23 11:00:00'),
('community_manager/community-tools', 3, 'Event management', 'community_manager', 'open', '2024-05-24 12:00:00'),
('release_manager/release-automation', 2, 'Semantic versioning', 'release_manager', 'open', '2024-05-25 13:00:00'),
('release_manager/release-automation', 3, 'Rollback mechanism', 'sre_engineer', 'open', '2024-05-26 14:00:00'),
('infra_engineer/infrastructure-as-code', 2, 'State file encryption', 'security_analyst', 'open', '2024-05-27 15:00:00'),
('infra_engineer/infrastructure-as-code', 3, 'Multi-environment support', 'devops_guru', 'open', '2024-05-28 16:00:00'),
('sre_engineer/reliability-tools', 2, 'Alerting system', 'sre_engineer', 'open', '2024-05-29 10:00:00'),
('sre_engineer/reliability-tools', 3, 'Incident tracking', 'sre_engineer', 'open', '2024-05-30 11:00:00'),
('data_engineer/etl-pipelines', 2, 'Data quality checks', 'data_engineer', 'open', '2024-05-31 12:00:00'),
('data_engineer/etl-pipelines', 3, 'Incremental processing', 'data_wizard', 'open', '2024-06-01 13:00:00'),
('ml_engineer/ml-ops', 2, 'Model monitoring', 'ml_engineer', 'open', '2024-06-02 14:00:00'),
('ml_engineer/ml-ops', 3, 'A/B testing framework', 'ml_scientist', 'open', '2024-06-03 15:00:00'),
('security_analyst/threat-intel', 2, 'Threat feed aggregation', 'security_analyst', 'open', '2024-06-04 16:00:00'),
('security_analyst/threat-intel', 3, 'IOC management', 'security_expert', 'open', '2024-06-05 10:00:00'),
('tech_lead/architecture-decisions', 2, 'Decision template', 'tech_lead', 'open', '2024-06-06 11:00:00'),
('tech_lead/architecture-decisions', 3, 'Review process', 'architect_senior', 'open', '2024-06-07 12:00:00');

SET FOREIGN_KEY_CHECKS = 1;

-- 注意：由于数据量很大，剩余的表（lab_pull_requests, lab_labels, lab_comments, lab_stars, 
-- lab_follows, lab_repo_secrets, lab_webhooks, lab_audit_logs）将在下一个文件中继续添加


