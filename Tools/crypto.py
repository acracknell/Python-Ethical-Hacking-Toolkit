import hashlib
from cryptography.fernet import Fernet

def read_file(prompt):
    path = input(prompt).strip()
    with open(path, "rb") as file:
        return path, file.read()

def write_file(path, data):
    with open(path, "xb") as file:
        file.write(data)
    print(f"Saved {path}")

def encrypt_file():
    path, data = read_file("File to encrypt: ")
    key = Fernet.generate_key()
    write_file(path + ".key", key)
    write_file(path + ".enc", Fernet(key).encrypt(data))

def decrypt_file():
    path, data = read_file("Encrypted file: ")
    _, key = read_file("Key file: ")
    try:
        plain = Fernet(key).decrypt(data)
    except Exception:
        raise ValueError("Wrong key or damaged file")
    write_file(path + ".dec", plain)

def hash_file():
    _, data = read_file("File to hash: ")
    print("SHA-256:", hashlib.sha256(data).hexdigest())