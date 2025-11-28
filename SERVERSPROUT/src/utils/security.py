import hashlib

def hash_password(password):
    # Returns SHA256 hashed password
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def verify_password(stored_hash, entered_password):
    # Checks entered password against stored hash
    return stored_hash == hash_password(entered_password)
