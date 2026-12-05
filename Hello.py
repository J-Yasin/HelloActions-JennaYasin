import os

name = os.environ.get("WHO_TO_GREET") or "GitHub Actions Student" #environment variable or empty

print(f"Hello {name}!")
print("This program is running inside GitHub Actions")