import socket
from flask import Flask, jsonify
import psutil

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@app.route("/system", methods=["GET"])
def system():
    try:
        # Имитируем реальные метрики, если psutil запущен внутри Docker-контейнера
        return jsonify(
            {
                "hostname": socket.gethostname(),
                "cpu": psutil.cpu_percent(interval=0.1),
                "memory": psutil.virtual_memory().percent,
                "disk": psutil.disk_usage("/").percent,
            }
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
