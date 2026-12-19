from flask import Flask, request
from flask_cors import CORS
import json
import subprocess
import glob
import os

app = Flask(__name__)
CORS(app)

def tim_file_rust():
    mau_duong_dan = [
        os.path.join("translator", "target", "debug", "translator.exe"),
        os.path.join("translator", "target", "release", "translator.exe"),
        os.path.join("translator", "target", "debug", "translator"),
        os.path.expanduser(r"~\AppData\Local\Ruststudio\cargo-target\debug\build\translator\*\out\translator.exe"),
    ]

    cac_file = []
    for mau in mau_duong_dan:
        cac_file.extend(glob.glob(mau))

    if not cac_file:
        raise FileNotFoundError("Không tìm thấy file thực thi Rust. Hãy chạy `cargo build` trong thư mục translator/ trước.")

    # Nếu có nhiều bản cũ/mới (do nhiều thư mục hash), lấy file được sửa gần nhất
    return max(cac_file, key=os.path.getmtime)

@app.route("/")
def hello_world():
    return "Hello World!"

@app.route("/dich")
def phien_dich():
    yeu_cau = request.args.get("cau", "")
    exe_path = tim_file_rust()
    ket_qua = subprocess.run(
        [exe_path, yeu_cau],
        capture_output=True,
        text=True,
        encoding="utf-8"
    )
    du_lieu = json.loads(ket_qua.stdout)
    return du_lieu
