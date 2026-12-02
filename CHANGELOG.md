# 更新日志

## 26.12.02.01 - 2026-12-02

- 新增 - GitHub / Gitee 手动发版流水线（打包 zip 并上传 Release）
- 新增 - `upgrade/sql/20261130_strict_mode_defaults.sql`（严格模式 NOT NULL 默认值，避免 1364）
- 优化 - 分站开通默认文章写入补齐字段；卡密补货写入 `update_time`
- 优化 - 后台 CSRF 抽成公共片段，MQ 等页统一引入
- 优化 - 安装脚本 / `data/fxfk.sql` 与严格模式默认对齐

## 26.11.03.06 - 2026-11-03

- 新增 - 伯乐发卡高级版 ThinkPHP5 源码初始化（GitHub / Gitee 双源）
- 新增 - 后台 Git 在线更新（检查更新 / 整包与增量）
- 新增 - 后台弹窗填写 Token 并自动保存到 `data/git_update.php`
- 新增 - 在线更新读取并展示 `CHANGELOG.md` 更新日志
- 新增 - 更新结束后自动执行 `upgrade/sql/*.sql`（记录在 `data/sql_applied.json`）
- 新增 - 卡密入库日志、销售/卡密统计、数据清理
- 新增 - 移动后台 madmin、USDT(TRC20) 等支付相关能力
