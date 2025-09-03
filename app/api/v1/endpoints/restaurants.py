#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/26 21:39
#
from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from app.models.schemas import RestaurantCreate, RestaurantResponse, RestaurantWithCommentsResponse
from app.services.restaurant_service import RestaurantService
from app.services.comment_service import CommentService
from app.api.dependencies import get_restaurant_service, get_comment_service

router = APIRouter()

@router.post("/", response_model=RestaurantResponse, status_code=status.HTTP_201_CREATED)
def create_restaurant(
    restaurant_data: RestaurantCreate,
    restaurant_service: RestaurantService = Depends(get_restaurant_service)
):
    """创建新餐厅"""
    try:
        return restaurant_service.create_restaurant(restaurant_data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{restaurant_id}", response_model=RestaurantResponse)
def get_restaurant(
    restaurant_id: str,
    restaurant_service: RestaurantService = Depends(get_restaurant_service)
):
    """获取餐厅信息"""
    restaurant = restaurant_service.get_restaurant(restaurant_id)
    if not restaurant:
        raise HTTPException(status_code=404, detail="餐厅不存在")
    return restaurant

@router.get("/", response_model=List[RestaurantResponse])
def get_restaurants(
    skip: int = 0,
    limit: int = 100,
    cuisine: Optional[str] = Query(None),
    location: Optional[str] = Query(None),
    restaurant_service: RestaurantService = Depends(get_restaurant_service)
):
    """获取餐厅列表（支持搜索）"""
    if cuisine or location:
        return restaurant_service.search_restaurants(cuisine, location)
    else:
        return restaurant_service.get_restaurants(skip, limit)