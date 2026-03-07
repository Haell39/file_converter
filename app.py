import os
import uuid
import tempfile
from pathlib import Path
from flask import Flask, request, jsonify, send_file, render_template
from converters.image_converter import convert_image
from converters.document_converter import convert_document
from converters.audio_converter import convert_audio
from converters.data_converter import convert_data

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 100 * 1024 * 1024  # 100 MB

UPLOAD_FOLDER = tempfile.mkdtemp()

CONVERSION_MAP = {
    # ── Images ──────────────────────────────────────────────────────────
    "png":  ["jpg", "webp", "bmp", "gif", "tiff"],
    "jpg":  ["png", "webp", "bmp", "gif", "tiff"],
    "jpeg": ["png", "webp", "bmp", "gif", "tiff"],
    "webp": ["png", "jpg", "bmp"],
    "bmp":  ["png", "jpg", "webp"],
    "gif":  ["png", "jpg"],
    "tiff": ["png", "jpg"],
    # ── Documents ───────────────────────────────────────────────────────
    "pdf":  ["txt"],
    "docx": ["txt"],
    "txt":  ["pdf", "md"],
    "md":   ["html", "txt", "pdf"],
    # ── Audio ───────────────────────────────────────────────────────────
    "mp3":  ["wav", "ogg", "flac"],
    "wav":  ["mp3", "ogg", "flac"],
    "ogg":  ["mp3", "wav"],
    "flac": ["mp3", "wav"],
    # ── Data ────────────────────────────────────────────────────────────
    "csv":  ["json", "xlsx"],
    "json": ["csv", "yaml", "xml"],
    "xml":  ["json", "csv"],
    "yaml": ["json", "csv"],
    "yml":  ["json", "csv"],
    "xlsx": ["csv", "json"],
    "xls":  ["csv", "json"],
}

CATEGORY_MAP = {
    "png": "image", "jpg": "image", "jpeg": "image", "webp": "image",
    "bmp": "image", "gif": "image", "tiff": "image",
    "pdf": "document", "docx": "document", "txt": "document", "md": "document",
    "mp3": "audio", "wav": "audio", "ogg": "audio", "flac": "audio",
    "csv": "data", "json": "data", "xml": "data", "yaml": "data",
    "yml": "data", "xlsx": "data", "xls": "data",
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/formats", methods=["POST"])
def get_formats():
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400
    file = request.files["file"]
    ext = Path(file.filename).suffix.lower().lstrip(".")
    formats = CONVERSION_MAP.get(ext, [])
    category = CATEGORY_MAP.get(ext, "unknown")
    return jsonify({"formats": formats, "input_format": ext, "category": category})


@app.route("/api/convert", methods=["POST"])
def convert():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    target_format = request.form.get("target_format", "").lower().strip()

    if not target_format:
        return jsonify({"error": "No target format specified"}), 400

    original_filename = file.filename or "file"
    ext = Path(original_filename).suffix.lower().lstrip(".")

    input_path = os.path.join(UPLOAD_FOLDER, f"{uuid.uuid4()}.{ext}")
    output_path = os.path.join(UPLOAD_FOLDER, f"{uuid.uuid4()}.{target_format}")

    file.save(input_path)

    try:
        category = CATEGORY_MAP.get(ext, "")
        if category == "image":
            convert_image(input_path, output_path, target_format)
        elif category == "document":
            convert_document(input_path, output_path, ext, target_format)
        elif category == "audio":
            convert_audio(input_path, output_path, ext, target_format)
        elif category == "data":
            convert_data(input_path, output_path, ext, target_format)
        else:
            return jsonify({"error": f"Unsupported input format: {ext}"}), 400

        stem = Path(original_filename).stem
        download_name = f"{stem}.{target_format}"
        return send_file(output_path, as_attachment=True, download_name=download_name)

    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

    finally:
        if os.path.exists(input_path):
            os.remove(input_path)
        # output file cleaned up after Flask streams it (next request cycle)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
