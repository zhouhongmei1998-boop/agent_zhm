-- 知识库文档表
CREATE TABLE IF NOT EXISTS `knowledge_documents` (
  `source_id` varchar(80) NOT NULL COMMENT '文档唯一标识（UUID）',
  `owner_user_id` varchar(80) NOT NULL COMMENT '所属用户ID',
  `filename` varchar(200) NOT NULL COMMENT '原始文件名',
  `subject` varchar(100) NOT NULL COMMENT '所属课程',
  `file_type` varchar(10) NOT NULL COMMENT '文件类型：pdf/md',
  `file_size` bigint NOT NULL DEFAULT '0' COMMENT '文件大小（字节）',
  `parser` varchar(50) NOT NULL DEFAULT 'auto' COMMENT '解析方式：mineru-precision/mineru-flash/markdown/auto',
  `ocr_enabled` tinyint(1) NOT NULL DEFAULT '0' COMMENT '是否启用OCR',
  `chunk_count` int NOT NULL DEFAULT '0' COMMENT '知识片段数量',
  `file_path` varchar(500) NOT NULL COMMENT '文件存储路径',
  `content_hash` varchar(64) NOT NULL COMMENT '文件内容SHA256哈希',
  `status` varchar(20) NOT NULL DEFAULT 'pending' COMMENT '处理状态：pending/processing/completed/failed',
  `error_message` text COMMENT '错误信息',
  `created_at` varchar(40) NOT NULL COMMENT '创建时间（ISO 8601 UTC）',
  `updated_at` varchar(40) NOT NULL COMMENT '更新时间（ISO 8601 UTC）',
  PRIMARY KEY (`source_id`),
  KEY `idx_knowledge_documents_owner` (`owner_user_id`,`updated_at` DESC),
  KEY `idx_knowledge_documents_subject` (`owner_user_id`,`subject`),
  KEY `idx_knowledge_documents_status` (`status`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='知识库文档表';

-- 知识库片段表（用于存储切分后的文档片段）
CREATE TABLE IF NOT EXISTS `knowledge_chunks` (
  `chunk_id` varchar(80) NOT NULL COMMENT '片段唯一标识（UUID）',
  `source_id` varchar(80) NOT NULL COMMENT '所属文档ID',
  `owner_user_id` varchar(80) NOT NULL COMMENT '所属用户ID',
  `chunk_index` int NOT NULL COMMENT '片段在文档中的序号',
  `content` longtext NOT NULL COMMENT '片段文本内容',
  `metadata_json` json COMMENT '元数据JSON（页码、章节等）',
  `token_count` int NOT NULL DEFAULT '0' COMMENT 'Token数量',
  `created_at` varchar(40) NOT NULL COMMENT '创建时间（ISO 8601 UTC）',
  PRIMARY KEY (`chunk_id`),
  KEY `idx_knowledge_chunks_source` (`source_id`,`chunk_index`),
  KEY `idx_knowledge_chunks_owner` (`owner_user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='知识库片段表';