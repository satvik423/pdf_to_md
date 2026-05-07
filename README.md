# PDF to Python Pages

Convert a PDF into a Python file containing a `list[str]`, where each list item represents one page of the PDF.

## Installation

Using `uv`:

```bash
uv add mistralai python-dotenv
```

Or using `pip`:

```bash
pip install mistralai python-dotenv
```

---

## Setup

Create a `.env` file:

```env
MISTRAL_API_KEY=your_api_key_here
```

---

## Usage

Run:

```bash
uv run .\main.py
```

Or:

```bash
python main.py
```

---
