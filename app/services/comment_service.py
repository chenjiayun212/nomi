#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/29 16:37
#

from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid
from app.models.schemas import CommentCreate, CommentResponse, CommentType
from app.utils.yaml_db import yaml_db


class CommentService:
    def __init__(self):
        self.collection_name = "comments"

    def create_comment(self, user_id: str,
                             comment_data: CommentCreate) -> CommentResponse:
        """创建评论/标记"""
        comment_id = f"comment_{uuid.uuid4().hex[:8]}"
        created_at = datetime.now()

        comment_dict = {
            "comment_id": comment_id,
            "user_id": user_id,
            "restaurant_id": comment_data.restaurant_id,
            "comment_type": comment_data.comment_type.value,
            "content": comment_data.content,
            "rating": comment_data.rating,
            "created_at": created_at.isoformat(),
            "updated_at": created_at.isoformat()
        }

        yaml_db.insert(self.collection_name, comment_dict)

        return CommentResponse(
            comment_id=comment_id,
            user_id=user_id,
            restaurant_id=comment_data.restaurant_id,
            comment_type=comment_data.comment_type,
            content=comment_data.content,
            rating=comment_data.rating,
            created_at=created_at,
            updated_at=created_at
        )

    def get_comments_by_restaurant(self, restaurant_id: str) -> List[
        CommentResponse]:
        """获取餐厅的所有评论"""
        all_comments_data = yaml_db.find_all(self.collection_name)
        restaurant_comments = []

        for comment_data in all_comments_data:
            if comment_data.get("restaurant_id") == restaurant_id:
                restaurant_comments.append(CommentResponse(
                    comment_id=comment_data["comment_id"],
                    user_id=comment_data["user_id"],
                    restaurant_id=comment_data["restaurant_id"],
                    comment_type=CommentType(comment_data["comment_type"]),
                    content=comment_data["content"],
                    rating=comment_data["rating"],
                    created_at=datetime.fromisoformat(
                        comment_data["created_at"]),
                    updated_at=datetime.fromisoformat(
                        comment_data["updated_at"])
                ))

        return restaurant_comments

    def get_user_comments(self, user_id: str,
                                comment_type: Optional[CommentType] = None) -> \
    List[CommentResponse]:
        """获取用户的所有评论/标记"""
        all_comments_data = yaml_db.find_all(self.collection_name)
        user_comments = []

        for comment_data in all_comments_data:
            if comment_data.get("user_id") == user_id:
                # 如果指定了类型，进行过滤
                if comment_type and comment_data.get(
                        "comment_type") != comment_type.value:
                    continue

                user_comments.append(CommentResponse(
                    comment_id=comment_data["comment_id"],
                    user_id=comment_data["user_id"],
                    restaurant_id=comment_data["restaurant_id"],
                    comment_type=CommentType(comment_data["comment_type"]),
                    content=comment_data["content"],
                    rating=comment_data["rating"],
                    created_at=datetime.fromisoformat(
                        comment_data["created_at"]),
                    updated_at=datetime.fromisoformat(
                        comment_data["updated_at"])
                ))

        return user_comments

    def delete_comment(self, comment_id: str, user_id: str) -> bool:
        """删除评论（只能删除自己的）"""
        all_comments_data = yaml_db.find_all(self.collection_name)

        for i, comment_data in enumerate(all_comments_data):
            if (comment_data.get("comment_id") == comment_id and
                    comment_data.get("user_id") == user_id):
                del all_comments_data[i]
                yaml_db.save_collection(self.collection_name,
                                              all_comments_data)
                return True

        return False