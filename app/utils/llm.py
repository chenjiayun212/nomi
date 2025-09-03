#  Copyright (c) 2025. Nanyong AIGC. All rights reserved.
#  This source code is proprietary and confidential. Unauthorized copying,
#  modification, distribution, or use of this file, via any medium, is strictly
#  prohibited without the express written permission of Nanyong AIGC.
#
#  Author: Jiayun Chen
#  Created: 2025/8/27 09:39
#

from openai import OpenAI
import json

class JsonLLM:

    def __init__(self):
        self.client = OpenAI(api_key="sk-6ab9d182ce264b80bd5b6f96ccf3343f",
                        base_url="https://api.deepseek.com")

    def setup_system_prompt(self, system_prompt: str):
        self.system_prompt = system_prompt

    def __call__(self, prompt: str):
        response = self.client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "You are a helpful assistant"
                                              "And you must answer in Chinese."
                                              "And you must answer in json format\n"
                                              f"{self.system_prompt}"},
                {"role": "user", "content": f"{prompt}"},
            ],
            stream=False,
            response_format={
                'type': 'json_object'
            }
        )

        return response.choices[0].message.content
