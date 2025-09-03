#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/29 15:49
#

from app.services.user_service import UserService
from app.services.restaurant_service import RestaurantService
from app.services.comment_service import CommentService
from app.services.suggestion_service import SuggestionService

def get_restaurant_service() -> RestaurantService:
    return RestaurantService()

def get_comment_service() -> CommentService:
    return CommentService()

def get_user_service() -> UserService:
    return UserService()

def get_suggestion_service() -> SuggestionService:
    return SuggestionService(
        user_service=get_user_service(),
        restaurant_service=get_restaurant_service(),
        comment_service=get_comment_service()
    )