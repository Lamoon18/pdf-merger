# PDF Merger

A lightweight Python script that merges multiple PDF files from a target directory into a single sorted PDF document.

## Features

- Automatically detects all `.pdf` files in the `arquivos/` directory (case-insensitive).
- Sorts files alphabetically before merging.
- Outputs a single combined file (`PDF Final.pdf`).

## Project Structure

```text
pdf-merger/
├── arquivos/           # Place input PDF files here
│   └── .gitkeep
├── .gitignore
├── merger.py           # Main merge script
├── README.md
└── requirements.txt
```

## Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/Lamoon18/pdf-merger.git](https://github.com/Lamoon18/pdf-merger.git)
   cd pdf-merger
   ```

2. Create and activate a virtual environment (optional):
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Place the PDF files you want to combine inside the `arquivos/` directory.
2. Run the script:
   ```bash
   python merger.py
   ```
3. The combined document will be saved as `PDF Final.pdf` in the project root.