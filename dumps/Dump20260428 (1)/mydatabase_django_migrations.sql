-- MySQL dump 10.13  Distrib 8.0.44, for Win64 (x86_64)
--
-- Host: localhost    Database: mydatabase
-- ------------------------------------------------------
-- Server version	8.0.44

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=26 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `django_migrations`
--

LOCK TABLES `django_migrations` WRITE;
/*!40000 ALTER TABLE `django_migrations` DISABLE KEYS */;
INSERT INTO `django_migrations` VALUES (1,'contenttypes','0001_initial','2026-03-18 10:00:11.547723'),(2,'auth','0001_initial','2026-03-18 10:00:11.857863'),(3,'admin','0001_initial','2026-03-18 10:00:11.933500'),(4,'admin','0002_logentry_remove_auto_add','2026-03-18 10:00:11.937300'),(5,'admin','0003_logentry_add_action_flag_choices','2026-03-18 10:00:11.940792'),(6,'contenttypes','0002_remove_content_type_name','2026-03-18 10:00:12.001987'),(7,'auth','0002_alter_permission_name_max_length','2026-03-18 10:00:12.038645'),(8,'auth','0003_alter_user_email_max_length','2026-03-18 10:00:12.051107'),(9,'auth','0004_alter_user_username_opts','2026-03-18 10:00:12.054688'),(10,'auth','0005_alter_user_last_login_null','2026-03-18 10:00:12.085483'),(11,'auth','0006_require_contenttypes_0002','2026-03-18 10:00:12.087504'),(12,'auth','0007_alter_validators_add_error_messages','2026-03-18 10:00:12.092011'),(13,'auth','0008_alter_user_username_max_length','2026-03-18 10:00:12.134277'),(14,'auth','0009_alter_user_last_name_max_length','2026-03-18 10:00:12.172489'),(15,'auth','0010_alter_group_name_max_length','2026-03-18 10:00:12.182043'),(16,'auth','0011_update_proxy_permissions','2026-03-18 10:00:12.186760'),(17,'auth','0012_alter_user_first_name_max_length','2026-03-18 10:00:12.225775'),(18,'sessions','0001_initial','2026-03-18 10:00:12.246359'),(19,'myapp','0001_initial','2026-03-19 13:16:20.535883'),(20,'myapp','0002_blog_contact_department_feedback_and_more','2026-03-20 10:15:50.829308'),(21,'myapp','0003_blog_comments_blog_date_blog_likes','2026-03-31 11:58:53.003241'),(22,'myapp','0004_procedure_alter_feedback_options_and_more','2026-04-01 13:03:08.542355'),(23,'myapp','0005_remove_procedure__heading_remove_procedure__img_and_more','2026-04-02 12:27:07.253664'),(24,'myapp','0002_categorysection_delete_procedure','2026-04-16 05:56:26.298638'),(25,'myapp','0003_category','2026-04-16 06:13:03.850730');
/*!40000 ALTER TABLE `django_migrations` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-04-28 11:06:05
