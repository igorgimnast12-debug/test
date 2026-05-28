
from flask import Flask, request

app = Flask(__name__)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def index(path):

    xff = request.headers.get("X-Forwarded-For", "NO HEADER")

    result = []

    result.append(f"Remote addr: {request.remote_addr}")
    result.append(f"X-Forwarded-For: {xff}")

    return "\n".join(result) + "\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
