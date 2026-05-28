import subprocess
import time
import os

from error_fixer import fix_error


BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


backend_dir = os.path.join(
    BASE_DIR,
    "generated",
    "AI-Task-Assistant",
    "backend"
)


backend_file = os.path.join(
    backend_dir,
    "main.py"
)


print("\n==============================")
print(" GENERATING PROJECT ")
print("==============================\n")


# Intentionally broken backend

with open(backend_file, "w", encoding="utf-8") as file:

    file.write("""

from fastapi import FastAPII

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

""")


print("Broken backend generated.\n")


print("==============================")
print(" RUNNING BACKEND ")
print("==============================\n")


try:

    subprocess.run(

        [
            "uvicorn",
            "main:app"
        ],

        cwd=backend_dir,

        check=True

    )

except subprocess.CalledProcessError as error:

    print("\nBackend crashed!\n")


    error_message = str(error)


    with open(backend_file, "r", encoding="utf-8") as file:

        broken_code = file.read()


    print("==============================")
    print(" ASKING AI TO FIX ERROR ")
    print("==============================\n")


    fixed_code = fix_error(
        error_message,
        broken_code
    )


    print("\nFIXED CODE:\n")

    print(fixed_code)


    with open(backend_file, "w", encoding="utf-8") as file:

        file.write(fixed_code)


    print("\nCode fixed successfully!\n")


    print("==============================")
    print(" RETRYING BACKEND ")
    print("==============================\n")


    time.sleep(2)


    subprocess.run(

        [
            "uvicorn",
            "main:app"
        ],

        cwd=backend_dir

    )