DROP TABLE IF EXISTS split_documents;
CREATE TABLE `split_documents` (
  `id` int NOT NULL AUTO_INCREMENT,
  `parent_id` int DEFAULT NULL,
  `start_page` int NOT NULL,
  `end_page` int NOT NULL,
  `total_page` int NOT NULL,
  `multi_patient_flag` tinyint(1) NOT NULL,
  `overall_confidence_flag` tinyint(1) NOT NULL,
  `payer_name` varchar(255) NOT NULL,
  `reason` varchar(3000) NOT NULL,
  `status` varchar(255) NOT NULL,
  `doclet_name` varchar(255) NOT NULL,
  `table_count` int DEFAULT '0',
  `table_toggle` int DEFAULT '0',
  `delete_flag` int DEFAULT '0',
  `user` varchar(255) DEFAULT NULL,
  `indicator` varchar(4096) DEFAULT '"''{}''"',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=156171 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

DESCRIBE split_documents;
select * from split_documents;
SHOW DATABASES;

SELECT start_page, end_page
FROM split_documents
WHERE parent_id = 22576
ORDER BY start_page ASC;

UPDATE split_documents
SET start_page = 10, end_page = 24
WHERE id = 98965;  -- or use parent_id + other criteria

