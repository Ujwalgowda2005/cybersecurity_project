# CipherDesk — File Encryption and Decryption Tool

A local Flask application for file encryption using AES-256-GCM and PBKDF2-HMAC-SHA256. Built as a cybersecurity learning project.

## Features
- AES-256-GCM authenticated encryption.
- PBKDF2-HMAC-SHA256 key derivation (600,000 iterations).
- Fresh 16-byte salt and 12-byte nonce for each encryption.
- Authentication failure on incorrect passwords or modified files.
- SQLite history stores operation metadata only, never passwords or file contents.
- Responsive dashboard, encrypt/decrypt pages and activity history.

## Run locally
1. Python 3.10+ required.
2. Create venv: `python -m venv .venv` then activate it.
3. Install: `python -m pip install -r requirements.txt`
4. Start: `python app.py`
5. Open `http://127.0.0.1:5000`.
6. Tests: `python -m pytest -q`.

## Encrypted format
`FET1` magic (4 bytes), version (1), PBKDF2 iterations (4), salt (16), nonce (12), then ciphertext and GCM authentication tag. Header is authenticated as AES-GCM additional data.

## Structure
`app.py`, `config.py`, `encryption/`, `database/`, `templates/`, `static/`, `tests/`, `docs/`.

## Limitations
Academic local demo, not a production multi-user service. Upload limit is 16 MB. Do not expose the development server publicly. Keep backups and never lose the password.

## GitHub
```bash
git init
git add .
git commit -m "Build AES file encryption tool"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/file-encryption-tool.git
git push -u origin main
```
Replace the remote URL with your own repository URL.
