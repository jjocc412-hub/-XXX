import time

import requests

from common.logger import logger


def send_request(method, url, name=None, **kwargs):
    logger.info(f"========== {name or '请求开始'} ==========")
    logger.info(f"[请求方式] {method}")
    logger.info(f"[请求地址] {url}")

    if kwargs:
        logger.debug(f"[请求参数] {kwargs}")

    start = time.time()

    try:
        response = requests.request(
            method=method,
            url=url,
            timeout=5,
            proxies={"http": None, "https": None},
            **kwargs
        )

        elapsed = time.time() - start
        logger.info(f"[响应状态码] {response.status_code}")
        logger.info(f"[接口耗时] {elapsed:.3f}s")

        try:
            logger.debug(f"[响应内容] {response.json()}")
        except ValueError:
            logger.debug(f"[响应内容] {response.text}")

        if response.status_code >= 400:
            logger.warning(f"[异常响应] 状态码异常: {response.status_code}")

        return response

    except Exception as exc:
        logger.error(f"[请求异常] {exc}")
        raise
