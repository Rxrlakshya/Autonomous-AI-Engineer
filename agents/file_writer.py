import os


def write_file(path, content):

    folder = os.path.dirname(path)

    os.makedirs(folder, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        file.write(content)

    print(f"Created: {path}")
    