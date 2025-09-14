#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/29 15:44
#

from typing import List, Optional
from datetime import datetime
import uuid
from app.models.schemas import UserCreate, UserResponse, UserUpdate
from app.utils.yaml_db import yaml_db


class UserService:
    def __init__(self):
        self.collection_name = "users"

    def create_user(self, user_data: UserCreate) -> UserResponse:
        """创建新用户"""
        user_id = f"user_{uuid.uuid4().hex[:8]}"
        created_at = datetime.now()

        user_dict = {
            "user_id": user_id,
            "username": user_data.username,
            "email": user_data.email,
            "preferences": user_data.preferences,
            "location": user_data.location,
            "created_at": created_at.isoformat(),
            # 注意：实际项目中密码应该加密存储！
            "password": user_data.password
        }

        # 保存到YAML
        yaml_db.insert(self.collection_name, user_dict)

        # 返回响应（不包含密码）
        return UserResponse(
            user_id=user_id,
            username=user_data.username,
            email=user_data.email,
            preferences=user_data.preferences,
            location=user_data.location,
            created_at=created_at
        )

    def get_user(self, user_id: str) -> Optional[UserResponse]:
        """获取用户信息"""
        user_data = yaml_db.find_by_id(self.collection_name, user_id)
        if not user_data:
            return None

        # 转换为响应模型
        return UserResponse(
            user_id=user_data["user_id"],
            username=user_data["username"],
            email=user_data["email"],
            preferences=user_data["preferences"],
            location=user_data.get("location"),
            created_at=datetime.fromisoformat(user_data["created_at"])
        )

    def get_users(self, skip: int = 0, limit: int = 100) -> List[
        UserResponse]:
        """获取用户列表"""
        all_users_data = yaml_db.find_all(self.collection_name)
        users = []

        for user_data in all_users_data[skip:skip + limit]:
            users.append(UserResponse(
                user_id=user_data["user_id"],
                username=user_data["username"],
                email=user_data["email"],
                preferences=user_data["preferences"],
                location=user_data.get("location"),
                created_at=datetime.fromisoformat(user_data["created_at"]),
                score=len(user_data["my_list"])
            ))

        return users

    def update_user(self, user_id: str,
                          user_data: UserUpdate) -> UserResponse:
        """更新用户信息"""
        update_dict = user_data.dict(exclude_unset=True)

        # 更新数据库
        updated_data = yaml_db.update(self.collection_name, user_id,
                                            update_dict)
        if not updated_data:
            raise ValueError("用户不存在")

        # 返回更新后的用户信息
        return UserResponse(
            user_id=updated_data["user_id"],
            username=updated_data["username"],
            email=updated_data["email"],
            preferences=updated_data["preferences"],
            location=updated_data.get("location"),
            created_at=datetime.fromisoformat(updated_data["created_at"])
        )

    def delete_user(self, user_id: str):
        """删除用户"""
        success = yaml_db.delete(self.collection_name, user_id)
        if not success:
            raise ValueError("用户不存在")

    def get_my_list(self, user_id: str) -> List[str]:
        """获取用户收藏列表的餐厅 id """
        user_data = yaml_db.find_by_id(self.collection_name, user_id)
        if not user_data:
            raise ValueError("用户不存在")
        return user_data.get("my_list", [])

    def update_my_list(self, user_id: str, new_my_list: List[str]) -> List[str]:
        """更新用户收藏列表的餐厅 id"""
        user_data = yaml_db.find_by_id(self.collection_name, user_id)
        if not user_data:
            raise ValueError("用户不存在")
        update_dict = {"my_list": new_my_list}
        updated_data = yaml_db.update(self.collection_name, user_id, update_dict)
        return updated_data.get("my_list", [])