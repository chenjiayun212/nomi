#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/27 09:32
#
# tests/services/test_suggestion_service.py
import pytest
from app.services.suggestion_service import SuggestionService
from app.models.schemas import SuggestionRequest, RestaurantSuggestion


class TestSuggestionService:
    """SuggestionService 测试类"""

    @pytest.fixture(autouse=True)
    def setup_method(self):
        """在每个测试方法前自动执行，用于初始化"""
        self.service = SuggestionService()
        # 这里可以添加一些通用的测试数据
        self.single_user_request = SuggestionRequest(
            user_ids=["user_123"],
            location="nanjing",
        )
        self.group_request = SuggestionRequest(
            user_ids=["user_123", "user_456", "user_789"],
            location="nanjing",
        )

    def test_get_single_user_suggestions_returns_list(self):
        """测试单用户推荐返回的是一个列表"""
        # Act
        suggestions = self.service.get_single_user_suggestions(
            self.single_user_request)

        # Assert
        assert isinstance(suggestions, list)
        # 可以添加更多断言，比如返回的对象类型
        if suggestions:
            assert all(
                isinstance(item, RestaurantSuggestion) for item in suggestions)

    def test_get_single_user_suggestions_with_empty_request(self):
        """测试处理空用户ID的情况"""
        # Arrange
        empty_request = SuggestionRequest(user_ids=[], location="nanjing")

        # Act & Assert
        with pytest.raises(ValueError):
            self.service.get_single_user_suggestions(empty_request)

    def test_get_group_suggestions_returns_list(self):
        """测试群组推荐返回的是一个列表"""
        # Act
        suggestions = self.service.get_group_suggestions(self.group_request)

        # Assert
        assert isinstance(suggestions, list)
        if suggestions:
            assert all(
                isinstance(item, RestaurantSuggestion) for item in suggestions)

    def test_get_group_suggestions_with_single_user(self):
        """测试群组推荐处理只有一个用户的情况"""
        # Arrange
        single_user_group_request = SuggestionRequest(
            user_ids=["user_123"],
            location="nanjing"
        )

        # Act
        suggestions = self.service.get_group_suggestions(
            single_user_group_request)

        # Assert
        assert isinstance(suggestions, list)


    def test_service_initialization(self):
        """测试服务初始化是否正确"""
        # Act
        service = SuggestionService()

        # Assert
        assert service is not None
        assert isinstance(service, SuggestionService)


# 可以添加一些集成测试（如果需要）
class TestSuggestionServiceIntegration:
    """集成测试类（示例）"""

    def test_suggestion_service_with_real_data(self):
        """测试服务与真实数据的集成"""
        # 注意：这只是一个示例，实际需要根据你的实现来写
        service = SuggestionService()
        request = SuggestionRequest(
            user_ids=["test_user"],
            location="nanjing"
        )

        result = service.get_single_user_suggestions(request)

        assert isinstance(result, list)
        # 这里可以添加更多针对真实数据的断言