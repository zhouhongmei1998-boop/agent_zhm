
####################
##  edu_agent_db
####################
DROP DATABASE IF EXISTS `edu_agent_db`;

####################
##  database edu_agent_db ddl
####################
CREATE DATABASE `edu_agent_db` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

use `edu_agent_db`;

####################
##  conversations
####################
DROP TABLE IF EXISTS `conversations`;

####################
##  table conversations ddl
####################
CREATE TABLE `conversations` (
  `thread_id` varchar(80) NOT NULL,
  `user_id` varchar(80) NOT NULL,
  `title` varchar(120) NOT NULL,
  `created_at` varchar(40) NOT NULL,
  `updated_at` varchar(40) NOT NULL,
  PRIMARY KEY (`thread_id`),
  KEY `idx_conversations_user_updated` (`user_id`,`updated_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

####################
##  course_plans
####################
DROP TABLE IF EXISTS `course_plans`;

####################
##  table course_plans ddl
####################
CREATE TABLE `course_plans` (
  `id` varchar(80) NOT NULL,
  `owner_user_id` varchar(80) NOT NULL,
  `thread_id` varchar(80) NOT NULL,
  `title` varchar(120) NOT NULL DEFAULT '',
  `subject` varchar(50) NOT NULL,
  `topic` varchar(120) NOT NULL DEFAULT '',
  `plan_json` json NOT NULL,
  `content` longtext,
  `created_at` varchar(40) NOT NULL,
  `updated_at` varchar(40) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_course_plans_owner` (`owner_user_id`,`thread_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

####################
##  question_sets
####################
DROP TABLE IF EXISTS `question_sets`;

####################
##  table question_sets ddl
####################
CREATE TABLE `question_sets` (
  `id` varchar(80) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '题集 ID（前缀 qset_）',
  `owner_user_id` varchar(80) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '所属教师 ID',
  `title` varchar(120) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '题集标题',
  `subject` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'Python' COMMENT '学科',
  `topic` varchar(120) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '知识点',
  `difficulty` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'medium' COMMENT '难度：easy=简单 / medium=中等 / hard=困难',
  `question_type` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'choice' COMMENT '题型：choice=选择题 / fill_blank=填空 / short_answer=简答 / mixed=综合',
  `question_count` int NOT NULL DEFAULT '0' COMMENT '题目数量',
  `questions_json` longtext COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '题目 JSON 数组，每项含 question/options/answer/explanation/difficulty',
  `favorite` tinyint(1) NOT NULL DEFAULT '0' COMMENT '是否收藏',
  `knowledge_point_id` varchar(80) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '关联知识点 ID',
  `source_thread_id` varchar(120) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '来源对话 thread_id（与 LangGraph 会话关联）',
  `created_at` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '创建时间',
  `updated_at` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '最后更新时间',
  PRIMARY KEY (`id`),
  KEY `idx_question_sets_owner_updated` (`owner_user_id`,`updated_at` DESC),
  KEY `idx_question_sets_subject_topic` (`owner_user_id`,`subject`,`topic`),
  CONSTRAINT `chk_question_sets_difficulty` CHECK ((`difficulty` in (_utf8mb4'easy',_utf8mb4'medium',_utf8mb4'hard')))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='题集表';

####################
##  submissions
####################
DROP TABLE IF EXISTS `submissions`;

####################
##  table submissions ddl
####################
CREATE TABLE `submissions` (
  `id` varchar(80) NOT NULL,
  `owner_user_id` varchar(80) NOT NULL,
  `mode` varchar(20) NOT NULL,
  `filename` varchar(200) NOT NULL,
  `subject` varchar(50) NOT NULL,
  `student_content` longtext NOT NULL,
  `standard_content` longtext NOT NULL,
  `result_json` json NOT NULL,
  `total_score` int NOT NULL,
  `confidence` double NOT NULL,
  `created_at` varchar(40) NOT NULL,
  `updated_at` varchar(40) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `idx_submissions_owner` (`owner_user_id`,`updated_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

####################
##  users
####################
DROP TABLE IF EXISTS `users`;

####################
##  table users ddl
####################
CREATE TABLE `users` (
  `id` varchar(80) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '用户唯一标识（UUID 字符串，admin 固定为 00000000-0000-0000-0000-000000000001）',
  `username` varchar(64) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '登录用户名（全局唯一）',
  `password_hash` varchar(128) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '密码哈希（PBKDF2-SHA256，120000 轮，hex 编码）',
  `password_salt` varchar(64) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '密码盐值（16 字节随机 hex）',
  `role` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'teacher' COMMENT '角色：admin=超级管理员 / teacher=教师 / student=学生',
  `full_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT '' COMMENT '用户姓名 / 显示名',
  `active` tinyint(1) NOT NULL DEFAULT '1' COMMENT '是否启用：1=启用，0=停用（停用账号无法登录）',
  `created_by` varchar(80) COLLATE utf8mb4_unicode_ci DEFAULT NULL COMMENT '创建者用户 ID（NULL 表示系统种子账号）',
  `created_at` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '创建时间（ISO 8601 UTC 字符串，由 Python 端生成）',
  `updated_at` varchar(40) COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '最后更新时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `idx_users_username` (`username`),
  KEY `idx_users_role_active` (`role`,`active`),
  KEY `idx_users_updated` (`updated_at` DESC),
  CONSTRAINT `chk_users_role` CHECK ((`role` in (_utf8mb4'admin',_utf8mb4'teacher',_utf8mb4'student')))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户账号表';

####################
##  users data
####################

####################
##  users data
####################
INSERT INTO `users`(`password_salt`,`role`,`full_name`,`updated_at`,`password_hash`,`active`,`created_at`,`id`,`username`) VALUES ('default_admin_salt','admin','Super Admin','2026-06-27 02:13:31','41209101c72c806d6df507033ab189e1ac87abbca6292f7a2fc0f373875f0a4d',true,'2026-06-27 02:13:31','00000000-0000-0000-0000-000000000001','admin');
INSERT INTO `users`(`password_salt`,`role`,`full_name`,`updated_at`,`password_hash`,`active`,`created_at`,`id`,`created_by`,`username`) VALUES ('fac303f103504fecac90b9e676dd5125','teacher','于洪波','2026-06-27T06:35:14+00:00','d854bad45a4f0e3f3e89ab8cb671619b3d25d7c170857087351fb4d068de858f',true,'2026-06-27T06:35:14+00:00','30667910-2a84-4d9a-98f7-da193278b9fa','00000000-0000-0000-0000-000000000001','yuhongbo');
INSERT INTO `users`(`password_salt`,`role`,`full_name`,`updated_at`,`password_hash`,`active`,`created_at`,`id`,`created_by`,`username`) VALUES ('93a0fa76279e1e0457a66b412319a33f','student','张三','2026-06-27T06:28:46+00:00','c8a6dacf2677ffb8833393f14d48c14c73a89dc1692c7e85f9381a94fd6607fc',true,'2026-06-27T06:28:46+00:00','57f518ee-5590-4a00-bf0c-f751ca4805c8','00000000-0000-0000-0000-000000000001','zhangsan');
INSERT INTO `users`(`password_salt`,`role`,`full_name`,`updated_at`,`password_hash`,`active`,`created_at`,`id`,`created_by`,`username`) VALUES ('c764f99ec8052e927f4e1a6184568929','student','lisi','2026-06-27T06:29:04+00:00','ebe2e4bbdbedf4dcb8329df2ec5c8bd42c6c0f411e3e0be418b6a51708ffe2f0',true,'2026-06-27T06:29:04+00:00','fce77192-efaf-4dba-96d1-85447d7259c3','00000000-0000-0000-0000-000000000001','lisi');
INSERT INTO `users`(`password_salt`,`role`,`full_name`,`updated_at`,`password_hash`,`active`,`created_at`,`id`,`username`) VALUES ('281f3816557fdb8910b13974f05397b6','teacher','演示教师','2026-07-01T00:06:39+00:00','1961245ec84050bacaa1f9b3a8ffb8b2d2d2b004f09da6cd077c4da14007452e',true,'2026-07-01T00:06:39+00:00','usr_e12013d0f6fa4e22821fc9366b28d912','teacher');

select * from users
