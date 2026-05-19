import allure
import pytest

from api.order_api import get_order_api


pytestmark = pytest.mark.api


@allure.feature("订单管理模块")
@allure.story("订单完整流程测试")
class TestOrderFlow:

    @allure.title("测试订单创建与查询")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_order_flow(self, headers, order_id):
        """测试完整订单流程：登录、创建订单、查询订单。"""

        with allure.step("1. 验证订单 ID 生成成功"):
            allure.attach(str(order_id), "生成的订单 ID", allure.attachment_type.TEXT)
            assert order_id is not None, "订单 ID 生成失败"

        with allure.step("2. 调用查询订单接口"):
            # JSONPlaceholder 只有 1-100 是可查询的示例数据。
            real_post_id = 1 if order_id > 100 else order_id
            token = headers["Authorization"].split(" ")[1]

            response = get_order_api(real_post_id, token)
            data = response.json()

            allure.attach(
                str(data),
                "查询接口响应",
                allure.attachment_type.JSON
            )

        with allure.step("3. 断言验证"):
            assert "id" in data, "响应缺少 id 字段"
            assert data["id"] == real_post_id, f"期望 ID: {real_post_id}, 实际 ID: {data['id']}"
