from trend_finder import get_github_trends
from ollama_client import ask_ollama


trends = get_github_trends()

prompt = f"""

You are an elite AI startup engineer.

These are trending GitHub repositories:

{trends}

Suggest ONE modern project idea.

IMPORTANT:
The project MUST feel like:
- a startup product
- a modern SaaS
- a useful AI tool
- something impressive on GitHub

AVOID:
- image classifiers
- chatbot clones
- sentiment analysis
- beginner tutorials
- generic ML projects

PREFER:
- AI automation
- productivity tools
- developer tools
- AI agents
- GenAI apps
- real-world systems

The project should:
- be beginner-to-intermediate
- use modern stack
- be deployable
- have impressive UI
- use APIs or AI models

Return ONLY this format:

Project Name:
<name>

Description:
<description>

Tech Stack:
<stack>

Features:
- feature
- feature
- feature

Difficulty:
<difficulty>

Why It Stands Out:
<reason>

"""

result = ask_ollama(prompt)

print("\n==============================")
print(" AI PROJECT SUGGESTION ")
print("==============================\n")

print(result)