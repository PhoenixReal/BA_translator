# BA Translator

[English](README.md) | [Tiếng Việt](README.vi.md)

A lightweight tool that translates vague client requests into clear technical meaning, calculates a **Scope Creep** warning score, and suggests a response — built with a **4-language pipeline**.

## Architecture & How It Works

```text
HTML/CSS/JS (Frontend UI)
   ↓  fetch("/dich?cau=...")
Python / Flask (API Gateway + glob auto-detection)
   ↓  subprocess.run([exe_path, yeu_cau])
Rust (CLI Core: keyword matching & JSON output)
   ↓  FFI (unsafe extern "C" + build.rs / cc crate)
C (Native Core: do_dai_cau scoring by string length)
```

- **Frontend (`index.html`, `style.css`, `app.js`):** Captures user input, encodes it via `encodeURIComponent`, calls the Flask API, and renders 3 result cards (`y_nghia`, `muc_do`, `tra_loi`).
- **Backend (`server.py`):** Runs a Flask API with `flask-cors`, uses `glob` to automatically locate the latest `translator.exe` (supporting both standard `translator/target/` and Ruststudio build directories), executes the Rust binary, and returns JSON.
- **Logic Core (`translator/src/main.rs`):** Reads CLI arguments, matches keywords (e.g., `"xịn hơn nữa"`), converts the string to `CString` to call the C function, and prints the JSON response.
- **Native Module (`translator/src/loi.c`, `translator/build.rs`):** Automatically compiled by Cargo via the `cc` crate. The `do_dai_cau(const char *str)` function uses `strlen` to return warning score tiers (`10`, `30`, `50`, `100`).

## Project Structure

```text
BA_Translator/
├── README.md
├── README.vi.md
├── index.html
├── style.css
├── app.js
├── server.py
└── translator/
    ├── Cargo.toml
    ├── build.rs
    └── src/
        ├── main.rs
        └── loi.c
```

## Setup & Usage

**Prerequisites:** Python 3, Rust/Cargo, and a C compiler (MSVC on Windows or GCC on Linux/macOS).

1. **Clone the repository**
   ```bash
   git clone https://github.com/PhoenixReal/BA_translator.git
   cd BA_Translator
   ```

2. **Build the Rust + C core**
   ```bash
   cd translator
   cargo build
   cd ..
   ```

3. **Set up Python & run the Flask server**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   # source .venv/bin/activate

   pip install -r requirements.txt
   flask --app server run
   ```

4. **Open the web UI**
   - Open `index.html` directly in your browser (or use Live Server).
   - Enter any client request (try a short phrase, a long sentence, or include `"xịn hơn nữa"`) and click **Phân tích & Dịch**.

> **Note:** If `server.py` cannot find `translator.exe`, check the path patterns inside `tim_file_rust()` to match your local Cargo target directory.

## Future Improvements

- **Expand keyword rules:** Add more vague client phrases (or move keywords into an external JSON/TOML config file instead of hardcoding them in `main.rs`).
- **Improve the C scoring module:** Count UTF-8 characters accurately instead of raw bytes (`strlen`), or combine length scoring with keyword weights from Rust.
- **Switch API to `POST` JSON:** Send requests in the body rather than query parameters (`?cau=...`) to safely handle longer text.
- **Structured JSON in Rust:** Use `serde` / `serde_json` instead of manual `println!` formatting to avoid breaking JSON on quotes (`"`).
- **Enhance UI/UX:** Add quick-fill sample buttons, Dark Mode, or dynamic color indicators based on the Scope Creep score.
## Contributing

Contributions are welcome! Once you have the project running via the **Setup** section above:

1. **Fork** this repo and create a feature branch: `git checkout -b feat/your-feature`.
2. **Edit & test** the full pipeline (`HTML/JS → Flask → Rust → C`).
   - Remember to re-run `cargo build` if you edit Rust/C, and update `requirements.txt` if you add Python packages.
3. **Commit & push** your branch, then open a **Pull Request** describing your change.