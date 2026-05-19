import pymysql

from common.config import DB_CONFIG, is_db_configured


def check_db_connection():
    if not is_db_configured():
        print("未配置 DB_PASSWORD，跳过数据库连接检查。")
        return

    try:
        conn = pymysql.connect(
            **DB_CONFIG,
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=False
        )
        with conn.cursor() as cur:
            cur.execute("SELECT VERSION() AS version")
            print("连接成功，MySQL 版本:", cur.fetchone()["version"])
        conn.close()
    except Exception as exc:
        print(f"连接失败: {exc}")


if __name__ == "__main__":
    check_db_connection()
