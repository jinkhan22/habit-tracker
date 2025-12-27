"""
Generate a secure SECRET_KEY for the application.
Run this and copy the output to your .env file.
"""
import secrets

if __name__ == "__main__":
    secret_key = secrets.token_urlsafe(32)
    print("=" * 60)
    print("Generated SECRET_KEY:")
    print("=" * 60)
    print(secret_key)
    print("=" * 60)
    print("\nCopy this key to your .env file:")
    print(f"SECRET_KEY={secret_key}")
    print("=" * 60)
