from flask import Flask, send_from_directory
from flask_cors import CORS
import os
import logging
from routes import url, image, pdf, email

app = Flask(__name__, static_folder="../frontend/build", static_url_path="/")
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "models"))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

os.environ["MODEL_DIR"] = MODEL_DIR
os.environ["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("server.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)


class UnicodeSafeFormatter(logging.Formatter):
    def format(self, record):
        record.msg = record.msg.encode('ascii', errors='replace').decode('ascii')
        return super().format(record)


for handler in logging.getLogger().handlers:
    if isinstance(handler, logging.StreamHandler) and not isinstance(handler, logging.FileHandler):
        handler.setFormatter(UnicodeSafeFormatter("%(asctime)s - %(levelname)s - %(message)s"))

app.register_blueprint(url.bp, url_prefix="/api/url")
app.register_blueprint(image.bp, url_prefix="/api/image")
app.register_blueprint(pdf.bp, url_prefix="/api/pdf")
app.register_blueprint(email.bp, url_prefix="/api/email")


@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve_static(path):
    if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, "index.html")


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
