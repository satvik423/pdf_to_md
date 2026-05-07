import base64
import os
from pathlib import Path

from dotenv import load_dotenv
from mistralai.client import Mistral

load_dotenv()


def pdf_to_page_list(pdf_path: str) -> list[str]:
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key:
        raise ValueError("MISTRAL_API_KEY not found in .env")

    pdf_file_path = Path(pdf_path)
    if not pdf_file_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_file_path}")

    with open(pdf_file_path, "rb") as f:
        pdf_b64 = base64.b64encode(f.read()).decode("utf-8")

    client = Mistral(api_key=api_key)

    response = client.ocr.process(
        model="mistral-ocr-latest",
        document={
            "type": "document_url",
            "document_url": f"data:application/pdf;base64,{pdf_b64}",
        },
        include_image_base64=False,
    )

    return [page.markdown for page in response.pages]


def save_as_python_file(pages: list[str], output_file: str) -> None:
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("pages = [\n")
        for page in pages:
            f.write(f"{page!r},\n")
        f.write("]\n")


if __name__ == "__main__":
    base_folder = "data/"
    pdf_file_path = "test.pdf"
    pages = pdf_to_page_list(    f"{base_folder}{pdf_file_path}")
    file_name = f"{base_folder}{Path(pdf_file_path).stem}_pages.py"
    save_as_python_file(pages, file_name)
    print(f"Saved {len(pages)} pages")
