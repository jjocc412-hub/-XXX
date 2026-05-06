import requests
import time
from common.logger import logger


def send_request(method, url, name=None, **kwargs):
    logger.info(f"========== {name or '请求开始'} ==========")
    logger.info(f"[请求方式] {method}")
    logger.info(f"[请求地址] {url}")

    # 👉 参数属于调试信息
    if kwargs:
        logger.debug(f"[请求参数] {kwargs}")

    start = time.time()

    try:
        res = requests.request(
            method=method,
            url=url,
            timeout=5,
            proxies={"http": None, "https": None},
            **kwargs
        )

        end = time.time()

        logger.info(f"[响应状态码] {res.status_code}")
        logger.info(f"[接口耗时] {end - start:.3f}s")

        # 👉 响应内容也应该是 DEBUG
        try:
            logger.debug(f"[响应内容] {res.json()}")
        except:
            logger.debug(f"[响应内容] {res.text}")

        # 👉 非200可以加 warning
        if res.status_code >= 400:
            logger.warning(f"[异常响应] 状态码异常: {res.status_code}")

        return res

    except Exception as e:
        logger.error(f"[请求异常] {e}")
        raise