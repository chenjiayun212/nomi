#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/29 15:52
#

import yaml
from typing import Dict, List, Any, Optional
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class YAMLDatabase:
    def __init__(self, db_path: str = "data"):
        self.db_path = Path(db_path)
        self.db_path.mkdir(exist_ok=True)
        logger.info(f"YAML数据库初始化，路径: {self.db_path.absolute()}")

    def _get_file_path(self, collection: str) -> Path:
        """获取集合对应的YAML文件路径"""
        return self.db_path / f"{collection}.yaml"

    def load_collection(self, collection: str) -> List[Dict[str, Any]]:
        """加载整个集合的数据"""
        file_path = self._get_file_path(collection)

        if not file_path.exists():
            logger.debug(f"集合文件不存在，创建空集合: {collection}")
            return []

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = yaml.safe_load(f) or []
                logger.debug(f"加载集合 {collection}: {len(data)} 条记录")
                return data
        except Exception as e:
            logger.error(f"加载集合 {collection} 失败: {e}")
            return []

    def save_collection(self, collection: str,
                              data: List[Dict[str, Any]]):
        """保存整个集合的数据"""
        file_path = self._get_file_path(collection)

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                yaml.dump(data, f, allow_unicode=True, sort_keys=False)
            logger.debug(f"保存集合 {collection}: {len(data)} 条记录")
        except Exception as e:
            logger.error(f"保存集合 {collection} 失败: {e}")
            raise

    def find_all(self, collection: str) -> List[Dict[str, Any]]:
        """查找集合中的所有文档"""
        return self.load_collection(collection)

    def find_by_id(self, collection: str, doc_id: str) -> Optional[
        Dict[str, Any]]:
        """根据ID查找文档"""
        documents = self.load_collection(collection)
        for doc in documents:
            if doc.get('id') == doc_id or doc.get('user_id') == doc_id or doc.get('restaurant_id') == doc_id:
                return doc
        return None

    def insert(self, collection: str, document: Dict[str, Any]) -> Dict[
        str, Any]:
        """插入新文档"""
        documents = self.load_collection(collection)
        documents.append(document)
        self.save_collection(collection, documents)
        return document

    def update(self, collection: str, doc_id: str,
                     update_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """更新文档"""
        documents = self.load_collection(collection)

        for i, doc in enumerate(documents):
            if doc.get('id') == doc_id or doc.get('user_id') == doc_id:
                # 合并更新数据
                documents[i].update(update_data)
                self.save_collection(collection, documents)
                return documents[i]

        return None

    def delete(self, collection: str, doc_id: str) -> bool:
        """删除文档"""
        documents = self.load_collection(collection)
        initial_length = len(documents)

        # 过滤掉要删除的文档
        documents = [doc for doc in documents
                     if
                     doc.get('id') != doc_id and doc.get('user_id') != doc_id]

        if len(documents) < initial_length:
            self.save_collection(collection, documents)
            return True
        return False


# 创建全局数据库实例
yaml_db = YAMLDatabase()