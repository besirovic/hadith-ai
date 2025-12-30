import os
import gc
from docling.document_converter import DocumentConverter

from config import RAW_DATA_PATH, PARSED_DATA_PATH

def parse_raw_data():
    os.makedirs(PARSED_DATA_PATH, exist_ok=True)
    converter = DocumentConverter()

    for filename in os.listdir(RAW_DATA_PATH):
        if filename.endswith('.pdf'):
            path = os.path.join(RAW_DATA_PATH, filename)
            output_path = os.path.join(PARSED_DATA_PATH, filename.replace('.pdf', '.json'))

            doc = converter.convert(path).document
            doc.save_as_json(output_path)
            
            # Clean up memory after each file
            del doc
            gc.collect()

if __name__ == '__main__':
    parse_raw_data()
