import hashlib
from cryptography.fernet import Fernet # used for the encryption and decryption

def read_file(prompt):
    path = input(prompt).strip()
    with open(path, "rb") as file: # open in binary read mode
        return path, file.read() # return name and contents

def write_file(path, data):
    # xb refuses to overwrite an existing file 
    with open(path, "xb") as file:
        file.write(data)
    print(f"Saved {path}")

def encrypt_file():
    path, data = read_file("File to encrypt: ")
    key = Fernet.generate_key() # makes a random key
    write_file(path + ".key", key) # saves the key
    write_file(path + ".enc", Fernet(key).encrypt(data)) # encrypts using symmetric encryption and saves

def decrypt_file():
    path, data = read_file("Encrypted file: ") # get encrypted file
    _, key = read_file("Key file: ") # get key, ignore name
    try:
        plain = Fernet(key).decrypt(data) # back to original
    except Exception:
        raise ValueError("Wrong key or damaged file")
    write_file(path + ".dec", plain)

def hash_file():
    _, data = read_file("File to hash: ")
    print("SHA-256:", hashlib.sha256(data).hexdigest()) # calculates and shows the hash