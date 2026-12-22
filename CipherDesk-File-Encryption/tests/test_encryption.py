import pytest
from encryption.encrypt import encrypt_bytes
from encryption.decrypt import decrypt_bytes
from encryption.crypto import CryptoError
def test_round_trip():
 data=b'file sample\x00bytes'; assert decrypt_bytes(encrypt_bytes(data,'correct-password-123'),'correct-password-123')==data
def test_randomized_encryption():
 assert encrypt_bytes(b'same','password-12345')!=encrypt_bytes(b'same','password-12345')
def test_wrong_password():
 with pytest.raises(CryptoError): decrypt_bytes(encrypt_bytes(b'data','correct-password'),'incorrect-password')
def test_tampering():
 x=bytearray(encrypt_bytes(b'data','correct-password')); x[-1]^=1
 with pytest.raises(CryptoError): decrypt_bytes(bytes(x),'correct-password')
def test_invalid_format():
 with pytest.raises(CryptoError): decrypt_bytes(b'not an encrypted file','password')
