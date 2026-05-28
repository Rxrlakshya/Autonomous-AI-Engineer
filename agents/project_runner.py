import subprocess
import os


backend_path = "generated/AI-Task-Assistant/backend"


print("\nStarting FastAPI server...\n")


subprocess.run(

    [
        "uvicorn",
        "main:app",
        "--reload"
    ],

    cwd=backend_path

)
