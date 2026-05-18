import pymysql

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "Ab081579",  # ⚠️ 替换为你的MySQL密码
    "database": "test_db",
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor,  # 返回字典格式，断言更直观
    "autocommit": False  # 🔑 测试必须关闭自动提交，靠事务控制数据隔离
}

try:
    conn = pymysql.connect(**DB_CONFIG)
    with conn.cursor() as cur:
        cur.execute("SELECT VERSION() AS version")
        print("✅ 连接成功！MySQL版本:", cur.fetchone()["version"])
    conn.close()
except Exception as e:
    print(f"❌ 连接失败: {e}")
