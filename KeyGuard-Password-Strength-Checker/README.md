# KeyGuard — Password Strength Checker

KeyGuard is a beginner-friendly cybersecurity project that checks password characteristics and explains ways to improve them. It is built with Python, Flask, HTML, CSS and JavaScript.

> **Privacy note:** Password analysis runs in the browser. The application sends only the strength label and numeric score to Flask when the user chooses to save an anonymous history entry. The raw password is not sent to the server or stored in the database.

## Features

- Weak / Medium / Strong educational strength classification.
- Character checks: length, uppercase, lowercase, numbers and special characters.
- Small common-password blocklist.
- Detection of predictable sequences and repeated characters.
- Contextual suggestions.
- Show / hide password control.
- Locally generated random password.
- Anonymous result history using SQLite.
- Responsive interface and basic automated tests.

## Project structure

```text
password-strength-checker/
├── app.py
├── config.py
├── requirements.txt
├── analyzer/
│   ├── __init__.py
│   ├── password_checker.py
│   ├── pattern_detector.py
│   └── suggestions.py
├── database/
│   ├── __init__.py
│   └── models.py
├── data/
│   └── common_passwords.txt
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── history.html
│   ├── settings.html
│   └── 404.html
├── static/
│   ├── css/style.css
│   └── js/script.js
├── tests/
│   ├── test_password_checker.py
│   └── test_patterns.py
└── docs/
    └── screenshots/
```

## Run locally on Windows

1. Install Python 3.10 or later.
2. Open this folder in VS Code.
3. Open Terminal → New Terminal.
4. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

6. Start the Flask application:

   ```powershell
   python app.py
   ```

7. Open `http://127.0.0.1:5000` in your browser.

Keep the terminal open while using the app. Press `Ctrl+C` to stop the server.

## Run tests

```powershell
pytest
```

## How the educational score works

The starter implementation adds points for length and character categories, then subtracts points for a common-password match, a predictable sequence or long repeated-character run. It maps the result to Weak, Medium or Strong.

This is deliberately a simple educational heuristic. It is **not** a standards-based entropy calculation, a breach check, a guarantee against guessing, or a substitute for a maintained password-strength estimator such as zxcvbn.

## Privacy and limitations

- Do not test a password that you currently use for an important account. Use a sample password.
- Raw passwords are evaluated in client-side JavaScript and are not sent to the Flask server.
- History stores only the score and strength label.
- The included common-password list is small and illustrative, not comprehensive.
- The random generator uses the browser Web Crypto API.
- For production use, review security, deployment settings, rate limits, logging, database retention and HTTPS configuration.

## Screenshots

See `docs/screenshots/` for interface preview images. They are illustrative project previews, not screenshots of a live deployment.

## Future enhancements

- Integrate zxcvbn for a more nuanced guessability estimate.
- Add a privacy-preserving breached-password range lookup.
- Expand the common-password blocklist from a maintained source.
- Add dark mode and language support.
- Add more test cases for Unicode and long passphrases.

## Author

Add your name, course and institution here before publishing.
