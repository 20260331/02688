-- 修复 admin 账号密码（当 init.sql 中旧哈希无法验证时使用）
-- 密码: admin123
-- 使用方式: mysql -u travel_user -p travel_recommend < fix_admin_password.sql
USE travel_recommend;
UPDATE `user` SET `password` = '$2b$12$/FFC5GfvwQRshv5XkuAjjeXBGJE6nJ5pK.V5WpgaKPvAW2RWVZgem' WHERE `username` = 'admin';
