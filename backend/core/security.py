import hashlib

def generate_unique_id(user_data: str) -> str:
    return hashlib.sha256(user_data.encode()).hexdigest()
