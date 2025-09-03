#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/29 16:39
#
from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from app.models.schemas import CommentCreate, CommentResponse, CommentType
from app.services.comment_service import CommentService
from app.api.dependencies import get_comment_service

router = APIRouter()

@router.post("/", response_model=CommentResponse, status_code=status.HTTP_201_CREATED)
def create_comment(
    user_id: str,  # 实际项目中应该从token获取
    comment_data: CommentCreate,
    comment_service: CommentService = Depends(get_comment_service)
):
    """创建评论/标记"""
    try:
        return comment_service.create_comment(user_id, comment_data)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/restaurant/{restaurant_id}", response_model=List[CommentResponse])
def get_restaurant_comments(
    restaurant_id: str,
    comment_service: CommentService = Depends(get_comment_service)
):
    """获取餐厅的所有评论"""
    return comment_service.get_comments_by_restaurant(restaurant_id)

@router.get("/user/{user_id}", response_model=List[CommentResponse])
def get_user_comments(
    user_id: str,
    comment_type: Optional[CommentType] = Query(None),
    comment_service: CommentService = Depends(get_comment_service)
):
    """获取用户的所有评论/标记"""
    return comment_service.get_user_comments(user_id, comment_type)

@router.delete("/{comment_id}")
def delete_comment(
    comment_id: str,
    user_id: str,  # 实际项目中应该从token获取
    comment_service: CommentService = Depends(get_comment_service)
):
    """删除评论"""
    success = comment_service.delete_comment(comment_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="评论不存在或无权删除")
    return {"message": "评论删除成功"}