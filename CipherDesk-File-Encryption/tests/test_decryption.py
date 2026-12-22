import pytest
from encryption.encrypt import encrypt_bytes
from encryption.decrypt import decrypt_bytes
from encryption.crypto import CryptoError
def test_empty_file_not_supported():
 with pytest.raises(ValueError): encrypt_bytes(b'','password-123')
def test_truncated_payload():
 with pytest.raises(CryptoError): decrypt_bytes(encrypt_bytes(b'hello','password-123')[:20],'password-123')
