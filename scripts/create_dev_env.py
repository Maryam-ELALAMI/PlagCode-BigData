"""Create a local-only .env with fresh random development credentials."""
from pathlib import Path
import secrets
import os

ROOT = Path(__file__).resolve().parents[1]


def main():
    postgres = secrets.token_hex(24)
    minio_user = "plagcode-" + secrets.token_hex(8)
    minio_password = secrets.token_hex(32)
    template = (ROOT / ".env.example").read_text()
    template = template.replace("REPLACE_POSTGRES_PASSWORD", postgres)
    template = template.replace("REPLACE_MINIO_ACCESS_KEY", minio_user)
    template = template.replace("REPLACE_MINIO_SECRET_KEY", minio_password)
    fd = os.open(ROOT / ".env", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as file:
        file.write(template)
    print("Created local .env (existing files are never overwritten).")


if __name__ == "__main__":
    main()
