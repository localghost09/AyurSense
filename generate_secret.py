"""Generate a secure SECRET_KEY for production and print it to stdout.

Usage:
    python generate_secret.py
"""
import secrets

def main():
    # 32 bytes -> 64 hex characters
    print(secrets.token_hex(32))

if __name__ == '__main__':
    main()
