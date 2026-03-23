/*
 Navicat Premium Data Transfer

 Source Server         : travel
 Source Server Type    : MySQL
 Source Server Version : 90100 (9.1.0)
 Source Host           : localhost:3306
 Source Schema         : travel

 Target Server Type    : MySQL
 Target Server Version : 90100 (9.1.0)
 File Encoding         : 65001

 Date: 07/05/2025 12:06:26
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for polls_userfavorite
-- ----------------------------
DROP TABLE IF EXISTS `polls_userfavorite`;
CREATE TABLE `polls_userfavorite`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `userid` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `product_id` int NOT NULL,
  `created_at` datetime NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `userid`(`userid` ASC, `product_id` ASC) USING BTREE,
  INDEX `product_id`(`product_id` ASC) USING BTREE,
  CONSTRAINT `polls_userfavorite_ibfk_1` FOREIGN KEY (`userid`) REFERENCES `polls_userinfo` (`userid`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `polls_userfavorite_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `travel_products` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 6 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of polls_userfavorite
-- ----------------------------
INSERT INTO `polls_userfavorite` VALUES (2, '21001', 1038, '2025-04-22 21:15:08');
INSERT INTO `polls_userfavorite` VALUES (3, '21001', 1037, '2025-04-22 21:15:10');
INSERT INTO `polls_userfavorite` VALUES (4, '21001', 1067, '2025-04-22 22:17:16');
INSERT INTO `polls_userfavorite` VALUES (5, '21001', 1353, '2025-05-07 10:44:28');

SET FOREIGN_KEY_CHECKS = 1;
