# Task 3 Report — Secure Coding Review

**Application reviewed:** Small Python Flask user-search demonstration  
**Student:** [Your name]  
**Date:** [Date]

## 1. Objective and scope
Review a small Flask application for common web security weaknesses and document remediation. The vulnerable sample is intentionally simplified for safe local demonstration; it is not a production application.

## 2. Findings

| ID | Finding | Risk | Evidence / explanation | Recommendation |
|---|---|---|---|---|
| F-01 | SQL injection risk | High | The vulnerable sample builds SQL by concatenating user-controlled input. | Use parameterized queries and validate input. |
| F-02 | Cross-site scripting (XSS) risk | High | User-controlled input is inserted into HTML and marked safe. | Keep template autoescaping enabled; never mark untrusted input as safe. |
| F-03 | Weak hard-coded secret | High | The vulnerable sample uses a predictable secret string. | Load a strong secret from environment/secret manager; rotate exposed secrets. |
| F-04 | Debug mode enabled | Medium | The vulnerable sample starts Flask with `debug=True`. | Disable debug mode outside local development. |
| F-05 | Missing response security headers | Medium | The vulnerable sample does not set basic browser security headers. | Add appropriate CSP, nosniff, frame and referrer policies. |
| F-06 | No input length validation | Low | The vulnerable sample accepts unrestricted search input. | Enforce reasonable server-side length and format limits. |

## 3. Remediation implemented
The `secure_app.py` version:
- Uses a random secret or `FLASK_SECRET_KEY` environment variable.
- Leaves Jinja autoescaping enabled and does not mark user input safe.
- Shows the correct parameterized-query pattern for future database integration.
- Limits the search input length.
- Disables debug mode.
- Adds baseline response security headers.
- Binds to `127.0.0.1` for local testing.

## 4. How to test
```bash
pip install -r requirements.txt
python vulnerable_app.py
```
Open `http://127.0.0.1:5000/?name=Alice` and inspect the source. Stop it with Ctrl+C.

Then run:
```bash
python secure_app.py
```
Open `http://127.0.0.1:5001/?name=Alice`. Try a harmless string such as `<b>test</b>` and compare how the two versions render it. Do not expose the vulnerable app to a public network.

## 5. Tools and method
Manual source inspection was used to identify unsafe SQL construction, unsafe HTML rendering, secret handling, debug settings, and missing headers. A production audit should also include dependency scanning, automated static analysis, authentication/authorization tests, and review of database code and deployment configuration.

## 6. Conclusion
The review identified common input-handling and configuration weaknesses. The secure sample demonstrates safer defaults and remediation patterns. Add screenshots and any actual tool output from your own testing before submission.
