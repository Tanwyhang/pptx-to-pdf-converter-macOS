# PPTX to PDF Pro Converter (macOS)

A premium batch converter for PowerPoint presentations to PDF format. Built with a modern dark-themed GUI and a high-fidelity native conversion engine.

## Features
- **Batch Processing**: Select multiple PPTX files and convert them all at once.
- **Naming Convention**: Automatically renames output files to `filename_CONVERTED.pdf`.
- **High Fidelity**: Uses a native conversion engine that preserves layouts, fonts, and images.
- **Stand-alone**: Does **not** require Microsoft PowerPoint to be installed.
- **Premium GUI**: Modern, dark-themed interface built with `customtkinter`.

## Prerequisites
- **macOS** (Intel or Apple Silicon)
- **Homebrew** (for system library installation)
- **Python 3.9+**

## Installation

### 1. Install System Dependencies
The conversion engine requires a graphical library called `libgdiplus`. Install it via Homebrew:
```bash
brew install mono-libgdiplus
```

**Apple Silicon Fix (M1/M2/M3):**
To ensure the library is detected correctly by Python, run these commands (requires password):
```bash
sudo mkdir -p /usr/local/lib
sudo ln -s /opt/homebrew/lib/libgdiplus.dylib /usr/local/lib/libgdiplus.dylib
```

### 2. Setup Python Environment
Create and activate a virtual environment, then install the Python dependencies:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
Ensure you are in the project folder and the virtual environment is active:
```bash
python app.py
```
*Or run it directly without activation:*
```bash
./venv/bin/python app.py
```

### Steps:
1. Click **Select Files** to pick your PPTX files.
2. Click **Convert All** to start the process.
3. Once finished, you'll find the PDF files in the same folders as your source presentations.

## Troubleshooting
If you see a `DllNotFoundException` or `TypeInitializationException`, ensure you have completed the **Apple Silicon Fix** commands in the Installation section above.
