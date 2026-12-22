import os,struct
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from .crypto import *
def derive_key(password,salt,iterations=PBKDF2_ITERATIONS):
 if not isinstance(password,str) or not password: raise ValueError('A password is required.')
 return PBKDF2HMAC(algorithm=hashes.SHA256(),length=KEY_SIZE,salt=salt,iterations=iterations).derive(password.encode())
def encrypt_bytes(data,password):
 if not data: raise ValueError('Cannot encrypt an empty file.')
 salt=os.urandom(SALT_SIZE); nonce=os.urandom(NONCE_SIZE); key=derive_key(password,salt)
 header=MAGIC+bytes([VERSION])+struct.pack('>I',PBKDF2_ITERATIONS)+salt+nonce
 return header+AESGCM(key).encrypt(nonce,data,header)
