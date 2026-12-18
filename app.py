import os
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

# FALHA 1: Chave AWS hardcoded
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "online", "service": "pagamentos-api"}), 200

@app.route("/diagnostico", methods=["GET"])
def diagnostico():
    host = request.args.get("host", "127.0.0.1")
    # FALHA 2: Command Injection (shell=True)
    resultado = subprocess.check_output(f"ping -c 1 {host}", shell=True, text=True)
    return jsonify({"host": host, "saida": resultado}), 200

if __name__ == "__main__":
    # FALHA 3: debug=True em produção
    app.run(host="0.0.0.0", port=5000, debug=True)
