# Task 3 — Secure Coding Review

This project intentionally contains two versions:
- `vulnerable_app.py`: deliberately unsafe, localhost-only audit target.
- `secure_app.py`: remediation example.

## Run
```bash
pip install -r requirements.txt
python vulnerable_app.py
```
Visit `http://127.0.0.1:5000/`. Stop with Ctrl+C.

Then:
```bash
python secure_app.py
```
Visit `http://127.0.0.1:5001/`.

## Safety
Never deploy or expose `vulnerable_app.py`. It is intentionally insecure and for source-code review only. The sample does not connect to a real database; the SQL statement is included to demonstrate the unsafe construction pattern. The secure file shows the parameterized query pattern to use when adding a database.

## Audit
See `audit_report.md` for findings, severity, fixes, and test instructions.
