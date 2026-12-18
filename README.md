IA

1. criar uma pasta onde ficarao as intrucoes criadas em Python e o virtualenv
2. criar o virtual env e instalar os packages com pip

	/pasta
		/venv
		file.py
		.env

mkdir pasta
python3 -m venv .venv 
source .venv/bin/activate
pip install openai, python_dotenv, bs4, requests, ipython


no arquivo .env:
	OPENAI_API_KEY= (criar chave API em https://platform.openai.com/)


no arquivo file.py:
	import os
	from dotenv import load_dotenv
	from IPython.display import Markdown, display
	from openai import OpenAI

	# Load environment variables in a file called .env
	load_dotenv(override=True)
	api_key = os.getenv('OPENAI_API_KEY')

	# PROMPT
	# Models like GPT have been trained to receive instructions in a particular way.
	# They expect to receive:
	# **A system prompt** that tells them what task they are performing and what tone they should use
	# **A user prompt** -- the conversation starter that they should reply to

	# exemplo de system prompt
	system_prompt = """
		You are a snarky assistant that analyzes the contents of a website,
		and provides a short, snarky, humorous summary, ignoring text that might be navigation related.
		Respond in markdown. Do not wrap the markdown in a code block - respond just with the markdown.
	"""
	# exemplo de user prompt
	user_prompt_prefix = """
		Here are the contents of a website.
		Provide a short summary of this website.
		If it includes news or announcements, then summarize these too.
	"""

	# funcao para criar esse formato de prompt e retornar um dicionario
	def messages_for(website):
    		return [
       			{"role": "system", "content": system_prompt},
        		{"role": "user", "content": user_prompt_prefix + website}
   		 ]

	# website = informacoes extraidas com scrapy em outro arquivo

	# chamado ao openAI
	def summarize(url):
    		website = fetch_website_contents(url)
    		response = openai.chat.completions.create(
        		model = "gpt-6-luna",
        		reasoning_effort = "none",
        		messages = messages_for(website)
    		)
		return response.choices[0].message.content



















