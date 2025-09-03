#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/26 21:35
#
#
#  Author: Jiayun Chen
#  Created: 2025/8/25 17:37
#

import logging
import os

from fastapi import FastAPI

from app.api.v1.api import api_router
from app.core.config import settings
from app.utils.logging_config import setup_logging

# 设置日志
LOG_LEVEL = logging.DEBUG if os.getenv('DEBUG', 'False').lower() == 'true' \
    else logging.INFO

setup_logging(log_level=LOG_LEVEL)

logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# 包含路由
app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/")
def root():
    logger.info("Welcome to Nomi API")
    return {"message": "Welcome to Nomi API"}
