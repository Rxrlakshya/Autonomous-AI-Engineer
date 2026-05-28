from ollama_client import ask_ollama


def fix_error(error_message, broken_code):

    prompt = f"""

You are an expert Python FastAPI engineer.

The following code has an error.

ERROR:
{error_message}

BROKEN CODE:
{broken_code}

Fix the code.

Return ONLY corrected Python code.
Do NOT explain anything.

"""

    fixed_code = ask_ollama(prompt)

    return fixed_code