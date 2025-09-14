#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/26 21:39
#
from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.models.schemas import UserCreate, UserResponse, UserUpdate, \
    RestaurantResponse
from app.services.user_service import UserService
from app.services.restaurant_service import RestaurantService
from app.api.dependencies import get_user_service, get_restaurant_service

router = APIRouter()

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service)
):
    """创建新用户"""
    try:
        return user_service.create_user(user_data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: str,
    user_service: UserService = Depends(get_user_service)
):
    """获取用户信息"""
    user = user_service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return user

@router.get("/", response_model=List[UserResponse])
async def get_users(
    skip: int = 0,
    limit: int = 100,
    user_service: UserService = Depends(get_user_service)
):
    """获取用户列表（分页）"""
    return user_service.get_users(skip=skip, limit=limit)

@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: str,
    user_data: UserUpdate,
    user_service: UserService = Depends(get_user_service)
):
    """更新用户信息"""
    try:
        return user_service.update_user(user_id, user_data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{user_id}")
async def delete_user(
    user_id: str,
    user_service: UserService = Depends(get_user_service)
):
    """删除用户"""
    try:
        user_service.delete_user(user_id)
        return {"message": "用户删除成功"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("/myList/{user_id}", response_model=List[RestaurantResponse])
async def get_user_my_list(
    user_id: str,
    user_service: UserService = Depends(get_user_service),
    restaurant_service: RestaurantService = Depends(get_restaurant_service),
):
    """获取用户的收藏列表"""
    user = user_service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="不存在")
    my_list = user_service.get_my_list(user_id)
    return [restaurant_service.get_restaurant(rid) for rid in my_list
            if restaurant_service.get_restaurant(rid)]

@router.put("/myList/{user_id}/", response_model=List[str])
async def update_user_my_list(
    user_id: str,
    new_my_list: List[str],
    user_service: UserService = Depends(get_user_service)
):
    """更新用户的收藏列表，添加或移除餐厅"""
    user = user_service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    try:
        updated_list = user_service.update_my_list(user_id, new_my_list)
        return updated_list
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))