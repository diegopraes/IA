#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 10:20:42 2026

@author: diegopraes
"""

import os
from dotenv import load_dotenv

load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')

# Create OpenAI client

from openai import OpenAI
openai = OpenAI()

response = openai.chat.completions.create(model="gpt-6-luna", 
                                          reasoning_effort="none", 
                                          messages=[{"role": "user", "content": "Tell me a fun fact"}])

print(response.choices[0].message.content)