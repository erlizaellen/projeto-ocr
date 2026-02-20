from pathlib import Path
import uuid
from flask import Flask, request, render_template, redirect, url_for, send_from_directory
import ocr
import os

UPLOAD_FOLDER = Path("uploads")
UPLOAD_FOLDER.mkdir(exist_ok=True)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = str(UPLOAD_FOLDER)


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('file')
    if not file:
        return redirect(url_for('index'))
    filename = f"{uuid.uuid4().hex}_{file.filename}"
    filepath = UPLOAD_FOLDER / filename
    file.save(filepath)
    results = ocr.process_input(str(filepath))
    text = "\n\n".join([t for _, t in results])
    return render_template('result.html', filename=file.filename, text=text)


@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':
    app.run(debug=True)
