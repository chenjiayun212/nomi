#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/26 21:39
#

from fastapi import APIRouter, Depends, HTTPException
from typing import List
from app.models.schemas import SuggestionRequest, RestaurantSuggestions
from app.services.suggestion_service import SuggestionService
from app.api.dependencies import get_suggestion_service

router = APIRouter()

@router.post("/single", response_model=RestaurantSuggestions)
def get_single_user_suggestions(
    request: SuggestionRequest,
    service: SuggestionService = Depends(get_suggestion_service)
):
    """为单个用户推荐餐厅"""
    try:
        return service.get_single_user_suggestions(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/group", response_model=RestaurantSuggestions)
def get_group_suggestions(
    request: SuggestionRequest,
    service: SuggestionService = Depends(get_suggestion_service)
):
    """为群组推荐餐厅"""
    try:
        return service.get_group_suggestions(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))