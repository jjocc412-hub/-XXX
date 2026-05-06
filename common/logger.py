import logging
import os
from datetime import datetime

# 创建日志目录
log_dir = "logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

# 日志文件名（按日期）
log_file = os.path.join(log_dir, f"{datetime.now().strftime('%Y-%m-%d')}.log")

def get_logger():
    logger = logging.getLogger("test_logger")

    if not logger.handlers:  # 防止重复添加
        logger.setLevel(logging.DEBUG)

        # 👉 控制台输出
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        # 👉 文件输出
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)

        # 👉 格式
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)

        # 添加 handler
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger

# 全局 logger
logger = get_logger()