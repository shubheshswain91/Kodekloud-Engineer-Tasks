# Clarify Bugs with AI

The devops AI Engineering team is developing tools to improve the clarity of developer-reported bugs. Developers often report issues informally, which makes them difficult to understand or reproduce.

You are tasked to build a Python-based AI Bug Description Clarifier that transforms such informal bug reports into clear, structured, and professional issue summaries.

Inside /root/openaiproject/bug_clarifier.py:

Initialize the OpenAI client with api_key and base_url read from the environment variables OPENAI_API_KEY and OPENAI_API_BASE (defined in /root/.bash_profile).

Define a function clarify_bug(description: str) -> str that builds a parameterized prompt to rewrite the raw bug description.

Send this prompt to the OpenAI Chat Completion API.

Use the following configuration for the API call:

model: gpt-5.6-luna
messages: user → the constructed prompt
max_tokens: 1024
temperature: 0.0
Use the input bug report:

 ` App keeps crashing when I click save.`

Store the AI response in a variable named response and print the clarified bug summary to the console.

Notes:

Function must use the developer's input description dynamically in the prompt.

Ensure you are working inside /root/openaiproject.

OpenAI credentials are available in /root/.bash_profile. Pass both api_key and base_url to the client: without base_url the client calls api.openai.com and the lab key is rejected with a 401 error.

Use hardcoded values for api_key and base_url when initializing the OpenAI client or read them from environment variables via os.environ.get('OPENAI_API_KEY') and os.environ.get('OPENAI_API_BASE').

Before running bug_clarifier.py, set up a virtual environment:

```
python3 -m venv venv && source venv/bin/activate && pip install openai

```
If echo $OPENAI_API_BASE prints nothing in your terminal, run source /root/.bash_profile first.

Maximum of 10 API requests allowed before rate limiting.


cd /root/openaiproject
source /root/.bash_profile
echo $OPENAI_API_BASE


python3 -m venv venv && source venv/bin/activate && pip install openai