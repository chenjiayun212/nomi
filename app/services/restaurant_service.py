#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/29 16:30
#
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid
from app.models.schemas import RestaurantCreate, RestaurantResponse, \
    RestaurantWithCommentsResponse
from app.utils.yaml_db import yaml_db


class RestaurantService:
    def __init__(self):
        self.collection_name = "restaurants"

    def create_restaurant(self, restaurant_data: RestaurantCreate) -> RestaurantResponse:
        """创建新餐厅"""
        restaurant_id = f"restaurant_{uuid.uuid4().hex[:8]}"
        created_at = datetime.now()

        restaurant_dict = {
            "restaurant_id": restaurant_id,
            "name": restaurant_data.name,
            "cuisine": restaurant_data.cuisine,
            "location": restaurant_data.location,
            "price_range": restaurant_data.price_range,
            "rating": restaurant_data.rating,
            "created_at": created_at.isoformat()
        }

        yaml_db.insert(self.collection_name, restaurant_dict)

        return RestaurantResponse(
            restaurant_id=restaurant_id,
            name=restaurant_data.name,
            cuisine=restaurant_data.cuisine,
            location=restaurant_data.location,
            price_range=restaurant_data.price_range,
            rating=restaurant_data.rating,
            created_at=created_at,
        )

    def get_restaurant(self, restaurant_id: str) -> Optional[
        RestaurantResponse]:
        """获取餐厅信息"""
        restaurant_data = yaml_db.find_by_id(self.collection_name,
                                                   restaurant_id)
        if not restaurant_data:
            return None

        return RestaurantResponse(
            restaurant_id=restaurant_data["restaurant_id"],
            name=restaurant_data["name"],
            cuisine=restaurant_data["cuisine"],
            location=restaurant_data["location"],
            price_range=restaurant_data["price_range"],
            rating=restaurant_data["rating"],
            created_at=datetime.fromisoformat(restaurant_data["created_at"])
        )

    def get_restaurants(self, skip: int = 0, limit: int = 100) -> List[
        RestaurantResponse]:
        """获取餐厅列表"""
        all_restaurants_data = yaml_db.find_all(self.collection_name)
        restaurants = []

        for restaurant_data in all_restaurants_data[skip:skip + limit]:
            restaurants.append(RestaurantResponse(
                restaurant_id=restaurant_data["restaurant_id"],
                name=restaurant_data["name"],
                cuisine=restaurant_data["cuisine"],
                location=restaurant_data["location"],
                price_range=restaurant_data["price_range"],
                rating=restaurant_data["rating"],
                created_at=datetime.fromisoformat(restaurant_data["created_at"])
            ))

        return restaurants

    def search_restaurants(self, cuisine: Optional[str] = None,
                                 location: Optional[str] = None) -> List[
        RestaurantResponse]:
        """搜索餐厅"""
        all_restaurants_data = yaml_db.find_all(self.collection_name)
        filtered_restaurants = []

        for restaurant_data in all_restaurants_data:
            # 根据条件过滤
            if cuisine and cuisine.lower() not in restaurant_data[
                "cuisine"].lower():
                continue
            if location and location.lower() not in restaurant_data[
                "location"].lower():
                continue

            filtered_restaurants.append(RestaurantResponse(
                restaurant_id=restaurant_data["restaurant_id"],
                name=restaurant_data["name"],
                cuisine=restaurant_data["cuisine"],
                location=restaurant_data["location"],
                price_range=restaurant_data["price_range"],
                rating=restaurant_data["rating"],
                created_at=datetime.fromisoformat(restaurant_data["created_at"])
            ))

        return filtered_restaurants