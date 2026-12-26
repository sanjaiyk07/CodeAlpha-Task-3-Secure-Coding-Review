from flask import Flask, request, render_template_string, abort
from markupsafe import escape
import os
import secrets

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=False,  # Set True when deployed behind HTTPS.
)

PAGE = """
<h2>Secure User Search Demo</h2>
<form method="get">
  <label for="name">Name</label>
  <input id="name" name="name" maxlength="60" value="{{ name }}">
  <button type="submit">Search</button>
</form>
<p>Search term: {{ name }}</p>
<p>Example parameterized query: SELECT * FROM users WHERE name = ?</p>
"""

@app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Content-Security-Policy"] = "default-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'"
    return response

@app.route("/")
def home():
    name = request.args.get("name", "")
    if len(name) > 60:
        abort(400, description="Search term is too long.")
    # Jinja autoescaping is enabled; do not mark user input as safe.
    # Use parameterized SQL in real database code:
    # cursor.execute("SELECT * FROM users WHERE name = ?", (name,))
    return render_template_string(PAGE, name=name)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
