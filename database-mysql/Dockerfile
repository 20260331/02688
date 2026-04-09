FROM mysql:8.0

# 设置环境变量
ENV MYSQL_ROOT_PASSWORD=root123456
ENV MYSQL_DATABASE=travel_recommend
ENV MYSQL_USER=travel
ENV MYSQL_PASSWORD=travel123456
ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8

# 复制初始化脚本
COPY init.sql /docker-entrypoint-initdb.d/

# 设置字符集配置
RUN echo '[mysqld]' > /etc/mysql/conf.d/charset.cnf && \
    echo 'character-set-server=utf8mb4' >> /etc/mysql/conf.d/charset.cnf && \
    echo 'collation-server=utf8mb4_unicode_ci' >> /etc/mysql/conf.d/charset.cnf && \
    echo '[client]' >> /etc/mysql/conf.d/charset.cnf && \
    echo 'default-character-set=utf8mb4' >> /etc/mysql/conf.d/charset.cnf

EXPOSE 3306
