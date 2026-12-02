-- ============================================================
-- 升级 SQL：2026.11.30
-- 严格模式兼容：NOT NULL 字段补 DEFAULT，避免 1364 Field doesn't have a default value
-- 适用：MySQL 5.5.3+ ~ 8.x / MariaDB 10.x（含 10.6.28）
-- 幂等：MODIFY 重复执行安全
-- 可由在线更新自动执行（upgrade/sql）
-- ============================================================
SET NAMES utf8mb4;


-- ----------------------------
-- think_addmaillog
-- ----------------------------
ALTER TABLE `think_addmaillog`
  MODIFY COLUMN `update_time` int(11) NOT NULL DEFAULT 0;

-- ----------------------------
-- think_article
-- ----------------------------
ALTER TABLE `think_article`
  MODIFY COLUMN `writer` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '作者';
ALTER TABLE `think_article`
  MODIFY COLUMN `ip` varchar(16) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '';
ALTER TABLE `think_article`
  MODIFY COLUMN `create_time` int(11) NOT NULL DEFAULT 0 COMMENT '创建时间';

-- ----------------------------
-- think_child_article
-- ----------------------------
ALTER TABLE `think_child_article`
  MODIFY COLUMN `memberid` int(11) NOT NULL DEFAULT 0;
ALTER TABLE `think_child_article`
  MODIFY COLUMN `writer` varchar(64) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '作者';
ALTER TABLE `think_child_article`
  MODIFY COLUMN `ip` varchar(16) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '';
ALTER TABLE `think_child_article`
  MODIFY COLUMN `create_time` int(11) NOT NULL DEFAULT 0 COMMENT '创建时间';

-- ----------------------------
-- think_info
-- ----------------------------
ALTER TABLE `think_info`
  MODIFY COLUMN `morder` varchar(185) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL DEFAULT '';
ALTER TABLE `think_info`
  MODIFY COLUMN `buynum` int(11) NOT NULL DEFAULT 0;

-- ----------------------------
-- think_info_history
-- ----------------------------
ALTER TABLE `think_info_history`
  MODIFY COLUMN `money` decimal(10, 2) NOT NULL DEFAULT 0.00;

-- ----------------------------
-- think_integralmall_order
-- ----------------------------
ALTER TABLE `think_integralmall_order`
  MODIFY COLUMN `buynum` int(11) NOT NULL DEFAULT 0;

-- ----------------------------
-- think_member
-- ----------------------------
ALTER TABLE `think_member`
  MODIFY COLUMN `update_time` int(11) NOT NULL DEFAULT 0 COMMENT '最后一次登录';

-- ----------------------------
-- think_member_money_log
-- ----------------------------
ALTER TABLE `think_member_money_log`
  MODIFY COLUMN `ip` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '';
ALTER TABLE `think_member_money_log`
  MODIFY COLUMN `make` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '';
ALTER TABLE `think_member_money_log`
  MODIFY COLUMN `create_time` int(11) NOT NULL DEFAULT 0;

-- ----------------------------
-- think_pay_give
-- ----------------------------
ALTER TABLE `think_pay_give`
  MODIFY COLUMN `create_time` int(11) NOT NULL DEFAULT 0;

-- ----------------------------
-- think_pay_order
-- ----------------------------
ALTER TABLE `think_pay_order`
  MODIFY COLUMN `close_date` bigint(20) NOT NULL DEFAULT 0;
ALTER TABLE `think_pay_order`
  MODIFY COLUMN `create_date` bigint(20) NOT NULL DEFAULT 0;
ALTER TABLE `think_pay_order`
  MODIFY COLUMN `is_auto` int(11) NOT NULL DEFAULT 0;
ALTER TABLE `think_pay_order`
  MODIFY COLUMN `pay_date` bigint(20) NOT NULL DEFAULT 0;
ALTER TABLE `think_pay_order`
  MODIFY COLUMN `price` double NOT NULL DEFAULT 0;
ALTER TABLE `think_pay_order`
  MODIFY COLUMN `really_price` double NOT NULL DEFAULT 0;
ALTER TABLE `think_pay_order`
  MODIFY COLUMN `state` int(11) NOT NULL DEFAULT 0;
ALTER TABLE `think_pay_order`
  MODIFY COLUMN `type` int(11) NOT NULL DEFAULT 0;

-- ----------------------------
-- think_pay_qrcode
-- ----------------------------
ALTER TABLE `think_pay_qrcode`
  MODIFY COLUMN `price` double NOT NULL DEFAULT 0;
ALTER TABLE `think_pay_qrcode`
  MODIFY COLUMN `type` int(11) NOT NULL DEFAULT 0;

-- think_tmp_price / think_tmp_uprice 为临时表，见 docs/20261130_mysql55_mariadb_compat.sql 重建

-- ----------------------------
-- think_usdt_order
-- ----------------------------
ALTER TABLE `think_usdt_order`
  MODIFY COLUMN `close_date` bigint(20) NOT NULL DEFAULT 0;
ALTER TABLE `think_usdt_order`
  MODIFY COLUMN `create_date` bigint(20) NOT NULL DEFAULT 0;
ALTER TABLE `think_usdt_order`
  MODIFY COLUMN `timeout` bigint(20) NOT NULL DEFAULT 0;
ALTER TABLE `think_usdt_order`
  MODIFY COLUMN `pay_date` bigint(20) NOT NULL DEFAULT 0;
ALTER TABLE `think_usdt_order`
  MODIFY COLUMN `price` double NOT NULL DEFAULT 0;
ALTER TABLE `think_usdt_order`
  MODIFY COLUMN `really_price` double NOT NULL DEFAULT 0;
ALTER TABLE `think_usdt_order`
  MODIFY COLUMN `state` int(11) NOT NULL DEFAULT 0;

UPDATE `think_config` SET `value`='26.11.30.03' WHERE `name`='version';
