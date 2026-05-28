from error_fixer import fix_error


file_path = r"generated\AI-Task-Assistant\backend\main.py"


error_message = """

ImportError: cannot import name 'FastAPII' from 'fastapi'

"""


with open(file_path, "r", encoding="utf-8") as file:

    broken_code = file.read()


print("\nBROKEN CODE:\n")

print(broken_code)


fixed_code = fix_error(error_message, broken_code)


print("\nFIXED CODE:\n")

print(fixed_code)


with open(file_path, "w", encoding="utf-8") as file:

    file.write(fixed_code)


print("\nBroken file fixed successfully!\n")