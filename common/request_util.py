# 公共方法（请求封装）
import requests

session = requests.Session()

def send_request(method,url,**kwargs):
    res = session.request(method,url,**kwargs)
    return res
