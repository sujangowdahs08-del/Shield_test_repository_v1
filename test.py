
from flask import Flask, request
import hashlib
import subprocess
import yaml

app = Flask(__name__)

# Gitleaks: fake AWS example credentials (not real credentials)
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

# Semgrep: weak hashing
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

# Semgrep: unsafe eval
def calculate():
    expression = request.args.get("expression", "1+1")
    return str(eval(expression))

# Semgrep: unsafe YAML loading
def load_config(data):
    return yaml.load(data)

# Semgrep: shell=True
def run_command(command):
    subprocess.run(command, shell=True)

@app.route("/")
def home():
    return "SHIELD Security Test Application"

@app.route("/calculate")
def calculator():
    return calculate()

if __name__ == "__main__":
    # Semgrep: debug mode enabled
    app.run(debug=True)
