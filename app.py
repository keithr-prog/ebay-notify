import hashlib
import os

from flask import Flask, request, jsonify

app = Flask(__name__)

VERIFICATION_TOKEN = os.environ.get("VERIFICATION_TOKEN", "")
ENDPOINT_URL = os.environ.get("ENDPOINT_URL", "")


@app.route("/", methods=["GET"])
def verify():
    challenge_code = request.args.get("challenge_code", "")
    hash_input = challenge_code + VERIFICATION_TOKEN + ENDPOINT_URL
    response_hash = hashlib.sha256(hash_input.encode()).hexdigest()
    return jsonify({"challengeResponse": response_hash})


@app.route("/", methods=["POST"])
def notification():
    return jsonify({"status": "OK"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
