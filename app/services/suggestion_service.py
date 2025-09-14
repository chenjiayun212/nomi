#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/26 21:42
#

import json
import logging
from typing import List

from pydantic_core.core_schema import model_schema
from app.services.comment_service import CommentService
from app.services.user_service import UserService
from app.services.restaurant_service import RestaurantService
from app.models.schemas import SuggestionRequest, RestaurantSuggestions
from app.utils.llm import JsonLLM

logger = logging.getLogger(__name__)

class SuggestionService:
    def __init__(
            self,
            user_service: UserService,
            restaurant_service: RestaurantService,
            comment_service: CommentService,
    ):
        self.user_service = user_service
        self.restaurant_service = restaurant_service
        self.comment_service = comment_service
        # 初始化推荐系统需要的组件
        self.llm = JsonLLM()
        suggestions_schema = RestaurantSuggestions.model_json_schema()
        self.llm.setup_system_prompt(f"你必须严格按照以下 JSON Schema 定义的结构返回数据："
                                     f"{json.dumps(suggestions_schema, indent=2, ensure_ascii=False)}")

    def get_single_user_suggestions(self, request: SuggestionRequest) -> \
            RestaurantSuggestions:
        """为单个用户获取推荐"""
        # 这里实现您的推荐逻辑
        # 可以调用您现有的 suggestions.py 中的函数
        if not request.user_ids or len(request.user_ids) != 1:
            raise ValueError("Single user suggestions require exactly one user ID.")
        logger.debug(f"TODO: Generating suggestions for single user: {request.user_ids[0]} at location: {request.location}")

        local_restaurants = self.restaurant_service.search_restaurants(location=request.location)
        logging.info(f"Local restaurants in {request.location}: {local_restaurants}")

        user_my_list = self.user_service.get_my_list(request.user_ids[0])

        restaurant_info = [self.restaurant_service.get_restaurant(uid) for uid in user_my_list]

        data = self.llm(f"为用户 {request.user_ids[0]} 在位置 {request.location} 推荐餐厅\n\n"
                        f"---\n\n"
                        f"用户现在的想法是：{request.current_idea}\n\n"
                        f"---\n\n"
                        f"用户历史上喜欢的餐厅排序（从喜欢到不喜欢）依次是：{restaurant_info}"
                        f"---\n\n"
                        f"在{request.location}的餐馆信息包括：{local_restaurants}")

        return RestaurantSuggestions(**json.loads(data))

    def get_group_suggestions(self, request: SuggestionRequest) -> \
            RestaurantSuggestions:
        """为群组获取推荐"""
        # 实现群组推荐逻辑
        logging.debug(f"TODO: Generating group suggestions for users: {request.user_ids} at location: {request.location}")
        # history_comments = self.comment_service.get_user_comments(request.user_ids[0])
        history_comments = (self.comment_service.get_user_comments(user_id) for user_id in request.user_ids)
        history_comments_str = "\n".join(f"用户 {user_id} 的评论: {comments}"
                                         for user_id, comments in zip(request.user_ids, history_comments))
        logging.info(f"User {request.user_ids} history comments: {history_comments_str}")
        local_restaurants = self.restaurant_service.search_restaurants(location=request.location)
        logging.info(f"Local restaurants in {request.location}: {local_restaurants}")

        data = self.llm(f"为用户 {request.user_ids[0]} 在位置 {request.location} 推荐餐厅\n\n"
                        f"---\n\n"
                        f"用户的历史评价是：{history_comments_str}\n\n"
                        f"---\n\n"
                        f"在{request.location}的餐馆信息包括：{local_restaurants}")

        return RestaurantSuggestions(**json.loads(data))

if __name__ == "__main__":

    def single_user_suggestions():
        service = SuggestionService()
        request = SuggestionRequest(
            user_ids=["user1"],
            location="nanjing",
        )
        suggestions = service.get_single_user_suggestions(request)
        print(f"single user suggestions: {suggestions}")
        assert isinstance(suggestions, list)
        print("Single user suggestions test passed.")

    def group_suggestions():
        service = SuggestionService()
        request = SuggestionRequest(
            user_ids=["user1", "user2"],
            location="nanjing",
        )
        suggestions = service.get_group_suggestions(request)
        print(f"group suggestions: {suggestions}")
        assert isinstance(suggestions, list)
        print("Group suggestions test passed.")

    single_user_suggestions()
    group_suggestions()