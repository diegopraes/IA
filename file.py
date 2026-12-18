#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 16:40:36 2026

@author: diegopraes
"""
import os
from dotenv import load_dotenv
from IPython.display import Markdown, display
from openai import OpenAI

from scraper import fetch_website_contents

# Load environment variables in a file called .env
load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')

openai = OpenAI()


##############
# PROMPT

system_prompt = """
You are a snarky assistant that analyzes the contents of a website,
and provides a short, snarky, humorous summary, ignoring text that might be navigation related.
Respond in markdown. Do not wrap the markdown in a code block - respond just with the markdown.
"""

user_prompt_prefix = """
Here are the contents of a website.
Provide a short summary of this website.
If it includes news or announcements, then summarize these too.
"""

# cria o modelo de prompt retornando um dicionario
def messages_for(website):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_prefix + website}
    ]


#############
# call the OpenAI API

def summarize(url):
    website = fetch_website_contents(url)
    response = openai.chat.completions.create(
        model = "gpt-6-luna",
        reasoning_effort = "none",
        messages = messages_for(website)
    )
    return response.choices[0].message.content

print(summarize("https://edwarddonner.com"))


