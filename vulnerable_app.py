# INTENTIONALLY VULNERABLE TRAINING APP.
# Local demonstration only. Never expose this app to the internet.
from flask import Flask, request, render_template_string

app = Flask(__name__)
# Deliberately hard-coded weak secret for audit demonstration.
app.secret_key = "password123"

PAGE = """
<h2>Training User Search (Vulnerable)</h2>
<form method="get"><input name="name" placeholder="Search name"><button>Search</button></form>
<div>Results: {{ result|safe }}</div>
"""

@app.route("/")
def home():
    name = request.args.get("name", "")
    # Deliberate SQL injection example: unsafe string concatenation.
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    # No database is executed in this minimal demo; query is displayed for review.
    # Deliberate XSS: user-controlled input is marked safe.
    return render_template_string(PAGE, result=f"Query constructed: {query} | Search: {name}")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
