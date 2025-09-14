#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/26 21:33
#
from enum import Enum

from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional
from datetime import datetime


# class RestaurantBase(BaseModel):
#     restaurant_id: str
#     name: str
#     description: str
#     tags: List[str]

# 餐厅相关模型
class RestaurantBase(BaseModel):
    name: str
    cuisine: str
    location: str
    price_range: str = Field(..., description="价格区间：¥, ¥¥, ¥¥¥, ¥¥¥¥")
    rating: float = Field(0.0, ge=0.0, le=5.0)

class SuggestionRequest(BaseModel):
    user_ids: List[str]
    location: str
    current_idea: str

class RestaurantSuggestionItem(RestaurantBase):
    match_score: float
    reasons: List[str]

class RestaurantSuggestions(BaseModel):
    suggestions: list[RestaurantSuggestionItem] = Field(
        description="推荐的餐馆列表",
    )
    summary: str = Field(description="对本次推荐的整体总结")
    area: str = Field(description="推荐餐馆所在的区域")


class UserBase(BaseModel):
    username: str
    email: EmailStr
    preferences: List[str] = []
    score: float = 0.0
    location: Optional[str] = None


class UserCreate(UserBase):
    password: str  # 实际项目中应该加密存储


class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    preferences: Optional[List[str]] = None
    location: Optional[str] = None


class UserResponse(UserBase):
    user_id: str
    created_at: datetime = datetime.now()

    class Config:
        from_attributes = True




class RestaurantCreate(RestaurantBase):
    pass


class RestaurantResponse(RestaurantBase):
    restaurant_id: str
    created_at: datetime

    class Config:
        from_attributes = True


# 评论类型枚举
class CommentType(str, Enum):
    LIKE = "like"  # 喜欢
    FAVORITE = "favorite"  # 收藏
    REVIEW = "review"  # 详细评价
    CHECKIN = "checkin"  # 打卡


# 评论/标记相关模型
class CommentBase(BaseModel):
    restaurant_id: str
    comment_type: CommentType
    content: Optional[str] = None
    rating: Optional[int] = Field(None, ge=1, le=5)


class CommentCreate(CommentBase):
    pass


class CommentResponse(CommentBase):
    comment_id: str
    user_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# 带用户信息的评论响应
class CommentWithUserResponse(CommentResponse):
    username: str


# 带评论信息的餐厅响应
class RestaurantWithCommentsResponse(RestaurantResponse):
    comments: List[CommentWithUserResponse] = []
    user_rating: Optional[float] = None