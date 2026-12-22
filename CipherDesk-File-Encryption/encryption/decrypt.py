import struct
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from .crypto import *
from .encrypt import derive_key
def decrypt_bytes(payload,password):
 if len(payload)<=HEADER_SIZE: raise CryptoError('File is too small or is not a supported encrypted file.')
 if payload[:4]!=MAGIC or payload[4]!=VERSION: raise CryptoError('Unsupported file format or version.')
 iterations=struct.unpack('>I',payload[5:9])[0]
 if not 100_000<=iterations<=2_000_000: raise CryptoError('Invalid encryption parameters.')
 salt=payload[9:25]; nonce=payload[25:37]; header=payload[:HEADER_SIZE]
 try: return AESGCM(derive_key(password,salt,iterations)).decrypt(nonce,payload[HEADER_SIZE:],header)
 except (InvalidTag,ValueError) as e: raise CryptoError('Decryption failed. Password may be incorrect or file may have changed.') from e
