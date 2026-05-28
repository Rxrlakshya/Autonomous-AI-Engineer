import os

from ollama_client import ask_ollama
from file_writer import write_file

from prompts import (
    README_PROMPT,
    BACKEND_PROMPT,
    FRONTEND_PROMPT
)


project_name = "AI-Task-Assistant"

base_path = f"generated/{project_name}"


folders = [
    f"{base_path}/backend",
    f"{base_path}/frontend",
    f"{base_path}/docs"
]


for folder in folders:
    os.makedirs(folder, exist_ok=True)


# README

readme = ask_ollama(README_PROMPT)

write_file(
    f"{base_path}/README.md",
    readme
)


# BACKEND

backend_code = ask_ollama(BACKEND_PROMPT)

write_file(
    f"{base_path}/backend/main.py",
    backend_code
)


# FRONTEND

frontend_code = ask_ollama(FRONTEND_PROMPT)

write_file(
    f"{base_path}/frontend/App.jsx",
    frontend_code
)


# REQUIREMENTS

requirements = """

fastapi
uvicorn

"""


write_file(
    f"{base_path}/requirements.txt",
    requirements
)


print("\nAI Project Generated Successfully!\n")