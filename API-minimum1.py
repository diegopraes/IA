#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 09:48:56 2026

@author: diegopraes
"""

#
import os
from dotenv import load_dotenv

load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')


# 
import requests

headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

# content = o que se quer
payload = {
    "model": "gpt-6-luna",
    "reasoning_effort": "none",
    "messages": [
        {"role": "user", "content": "Tell me a fun fact"}]
}

response = requests.post(
    "https://api.openai.com/v1/chat/completions",
    headers=headers,
    json=payload
)

# resposta completa
response.json()

# content isolado
print(response.json()["choices"][0]["message"]["content"])





