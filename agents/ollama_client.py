import requests


def clean_response(text):

    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:

        if (
            line.startswith("```")
            or line.startswith("The error occurred")
            or line.startswith("Explanation")
        ):
            continue

        cleaned_lines.append(line)

    cleaned_text = "\n".join(cleaned_lines)

    return cleaned_text.strip()


def ask_ollama(prompt):

    try:

        response = requests.post(

            "http://localhost:11434/api/generate",

            json={
                "model": "qwen2.5-coder:1.5b",
                "prompt": prompt,
                "stream": False
            },

            timeout=120

        )

        result = response.json()["response"]

        return clean_response(result)

    except Exception as error:

        print("\nOLLAMA ERROR:\n")

        print(error)

        return ""

