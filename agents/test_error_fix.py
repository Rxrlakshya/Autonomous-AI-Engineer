from error_fixer import fix_error


error_message = """

ImportError: cannot import name 'FastAPII' from 'fastapi'

"""


broken_code = """

from fastapi import FastAPII

app = FastAPII()

@app.get("/")
def read_root():
    return {"Hello": "World"}

"""


print("\nSending broken code to AI...\n")


fixed = fix_error(error_message, broken_code)


print("\n========================")
print(" FIXED CODE ")
print("========================\n")

print(fixed)