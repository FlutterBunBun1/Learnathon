import PyPDF2
import re


def clean_text(text_to_be_cleaned):
    text_to_be_cleaned = text_to_be_cleaned.replace('\n', ' ')
    text_to_be_cleaned = re.sub(r'\s+', ' ', text_to_be_cleaned)
    return text_to_be_cleaned


def extract_text_from_pdf(location):
    text_list = []
    with open(location, "rb") as (pdf_file):
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        num_pages = len(pdf_reader.pages)

        for page_num in range(num_pages):
            page = pdf_reader.pages[page_num]
            text = page.extract_text()
            text = clean_text(text)
            text = text.replace('\n', ' ')
            text = re.sub(r'\s+', ' ', text)
            print("***", page_num, len(text))
            print(text)
            text_list.append(text)

    return text_list
pdf_path = "Basic Chemistry notes.pdf"
