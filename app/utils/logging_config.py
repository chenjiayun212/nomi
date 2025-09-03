#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/26 21:48
#
#
#  Author: Jiayun Chen
#  Created: 2025/8/26 11:49
#
import logging
import colorlog
import sys
from logging.handlers import RotatingFileHandler
import os


def setup_logging(log_level=logging.INFO, log_file=None):
    """
    统一配置日志
    :param log_level: 日志级别
    :param log_file: 日志文件路径（可选）
    """
    # 获取根日志器
    logger = logging.getLogger()
    logger.setLevel(log_level)

    # 清除现有的处理器（避免重复）
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)

    # 创建格式化器
    formatter = colorlog.ColoredFormatter(
        "%(log_color)s%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        log_colors={
            'DEBUG': 'cyan',
            'INFO': 'green',
            'WARNING': 'yellow',
            'ERROR': 'red',
            'CRITICAL': 'red,bg_white',
        }
    )

    # 控制台处理器
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 文件处理器（如果指定了日志文件）
    if log_file:
        # 确保日志目录存在
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        file_handler = RotatingFileHandler(
            log_file, maxBytes=10 * 1024 * 1024, backupCount=5
            # 10MB per file, keep 5 backups
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger



# 可以根据环境变量设置日志级别