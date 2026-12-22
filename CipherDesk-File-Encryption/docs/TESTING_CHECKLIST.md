# Testing checklist

Run `python -m pytest -q` and record your actual results.

| Scenario | Expected result | Status |
|---|---|---|
| Correct password | Original bytes restored | Pending local run |
| Wrong password | Authentication error, no output | Pending local run |
| Modified encrypted file | Authentication error | Pending local run |
| Empty file | Validation message | Pending local run |
| File over 16 MB | Request rejected | Pending local run |
| Operation history | Successful metadata displayed | Pending local run |

Do not mark a test passed until you run it on your own computer.
