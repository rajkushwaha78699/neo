from cryptography.fernet import Fernet

def generate_key():
    return Fernet.generate_key()

def encrypt_message(message: str, key: bytes):
    f = Fernet(key)
    return f.encrypt(message.encode())

def decrypt_message(token: bytes, key: bytes):
    f = Fernet(key)
    return f.decrypt(token).decode()
