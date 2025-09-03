#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/26 21:35
#

import os

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings
from typing import List, Optional


class Settings(BaseSettings):
    # 项目配置
    PROJECT_NAME: str = "Nomi"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # 服务器配置
    HOST: str = "127.0.0.35"
    PORT: int = 8000
    RELOAD: bool = True


    class Config:
        env_file = ".env"
        case_sensitive = True
        # extra = "allow" # 允许额外的环境变量


settings = Settings()