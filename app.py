import os
import subprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

# CORREÇÃO 1: Segredos lidos de variáveis de ambiente (nunca hardcoded)
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "online", "service": "pagamentos-api"}), 200

@app.route("/diagnostico", methods=["GET"])
def diagnostico():
    host = request.args.get("host", "127.0.0.1")
    # CORREÇÃO 2: Sem shell=True (passando comando como lista para evitar Command Injection)
    resultado = subprocess.check_output(["ping", "-c", "1", host], text=True)
    return jsonify({"host": host, "saida": resultado}), 200

if __name__ == "__main__":
    # CORREÇÃO 3: Modo debug desativado em produção
    app.run(host="0.0.0.0", port=5000, debug=False)
