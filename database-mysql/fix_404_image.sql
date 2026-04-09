-- 修复 404 图片链接 (photo-1605310742873-6e73af1dc0d7)
-- 使用方式: docker exec -i travel-mysql mysql -u travel_user -ptravel123456 travel_recommend < database-mysql/fix_404_image.sql
USE travel_recommend;
UPDATE `attraction` SET `cover_image` = REPLACE(`cover_image`, 'https://images.unsplash.com/photo-1605310742873-6e73af1dc0d7?w=800', 'https://images.unsplash.com/photo-1597466599360-3b9775841aec?w=800') WHERE `cover_image` LIKE '%1605310742873%';
UPDATE `attraction` SET `images` = REPLACE(`images`, 'https://images.unsplash.com/photo-1605310742873-6e73af1dc0d7?w=800', 'https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800') WHERE `images` LIKE '%1605310742873%';
