CREATE DATABASE IF NOT EXISTS BucketList;

USE BucketList;

CREATE TABLE IF NOT EXISTS tbl_user (
    user_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_name VARCHAR(45),
    user_username VARCHAR(45),
    user_password VARCHAR(255)
);

DELIMITER $$

CREATE PROCEDURE sp_createUser(
    IN p_name VARCHAR(20),
    IN p_username VARCHAR(20),
    IN p_password VARCHAR(255)
)
BEGIN
    IF EXISTS (
        SELECT 1
        FROM tbl_user
        WHERE user_username = p_username
    ) THEN
        SELECT 'Username Exists !!';
    ELSE
        INSERT INTO tbl_user (
            user_name,
            user_username,
            user_password
        )
        VALUES (
            p_name,
            p_username,
            p_password
        );
    END IF;
END $$

DELIMITER ;