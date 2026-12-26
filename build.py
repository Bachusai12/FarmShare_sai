import os
import subprocess
import sys


def main():
    if not os.getenv("DATABASE_URL"):
        print("DATABASE_URL is not configured; skipping production database migrations.")
        return

    subprocess.run(
        [sys.executable, "manage.py", "migrate", "--noinput"],
        check=True,
    )


if __name__ == "__main__":
    main()
