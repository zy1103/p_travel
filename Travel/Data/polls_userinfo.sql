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

 Date: 07/05/2025 12:07:04
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for polls_userinfo
-- ----------------------------
DROP TABLE IF EXISTS `polls_userinfo`;
CREATE TABLE `polls_userinfo`  (
  `userid` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `username` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `password` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `e-mail` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `number` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  PRIMARY KEY (`userid`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of polls_userinfo
-- ----------------------------
INSERT INTO `polls_userinfo` VALUES ('', 'zahngshan', '123456', '7628347@qq.com', '123456789');
INSERT INTO `polls_userinfo` VALUES ('0', 'li', '123456', '24125636@qq.com', '1324316725');
INSERT INTO `polls_userinfo` VALUES ('21001', '张珊', '123456', '145243789@qq.com', '16735657');
INSERT INTO `polls_userinfo` VALUES ('3', 'haha', '123456', '534263@qq.com', '18872263554');
INSERT INTO `polls_userinfo` VALUES ('5', '张山', '123456', '16243725@qq.com', '198366493224');
INSERT INTO `polls_userinfo` VALUES ('7', '丽萍', '123456', '76637352@qq.com', '15652438762');
INSERT INTO `polls_userinfo` VALUES ('9', '于', '123456', '72638648qq.com', '19743253674863');

SET FOREIGN_KEY_CHECKS = 1;
