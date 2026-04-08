import MySQLdb

try:
    # 连接到MySQL服务器（不指定数据库）
    conn = MySQLdb.connect(
        host='127.0.0.1',
        user='root',
        password='wally123',
        port=3306
    )
    
    # 创建游标对象
    cursor = conn.cursor()
    
    # 创建数据库
    cursor.execute("CREATE DATABASE IF NOT EXISTS automation_test_platform CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
    
    print("数据库创建成功")
    
    # 关闭游标和连接
    cursor.close()
    conn.close()
except Exception as e:
    print(f"创建数据库时出错: {e}")
