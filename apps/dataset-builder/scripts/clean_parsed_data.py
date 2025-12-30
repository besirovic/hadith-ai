import os
import re
from docling_core.types.doc import DoclingDocument

from config import PARSED_DATA_PATH, CLEAN_DATA_PATH

def clean_parsed_data():
    os.makedirs(CLEAN_DATA_PATH, exist_ok=True)

    for filename in os.listdir(PARSED_DATA_PATH):
        print(f"Processing {filename}")
        doc = DoclingDocument.load_from_json(os.path.join(PARSED_DATA_PATH, filename))
        output_path = os.path.join(CLEAN_DATA_PATH, filename.replace('.json', '.txt'))

        allowed_labels = ['text']
        only_allowed_text = [item for item in doc.texts if item.label in allowed_labels and not re.fullmatch(r"SAHIH BUKHARI BOOK(?: \d+.*)?", item.text)]

        texts = [item.text for item in only_allowed_text]

        with open(output_path, 'w', encoding='utf-8') as f:
            print(f"Writing clean data for {filename}")
            for idx, text in enumerate(texts):
                if text.startswith("Narrated By"):
                    if idx > 0:
                        f.write("\n")
                else:
                    f.write(" ")

                clean_text = re.sub(r"\(See Hadith No\. .*?\)", "", text).strip()
                f.write(clean_text)

    print("Finished cleaning parsed data")

if __name__ == '__main__':
    clean_parsed_data()

"""
# Convert stored data into dataset
# Upload dataset to HF
# Upload all PDFs to HF
"""