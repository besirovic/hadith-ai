import os
import shutil
from datasets import load_dataset

from config import RAW_DATA_PATH, RAW_DATA_DATASET

def get_raw_data():
    os.makedirs(RAW_DATA_PATH, exist_ok=True)

    print('Downloading raw data...')

    ds = load_dataset(RAW_DATA_DATASET)

    print('Extracting raw data...')

    for name, data in ds.items():
        for idx, file in enumerate(data):
            pdf_file = file['pdf']
            filename = file.get('filename', f"document_{idx}.pdf")
            output_path = os.path.join(RAW_DATA_PATH, filename)

            if isinstance(pdf_file, dict) and 'path' in pdf_file:
                shutil.copy(pdf_file['path'], output_path)
            elif hasattr(pdf_file, 'path'):
                shutil.copy(pdf_file.path, output_path)
            else:
                with open(output_path, 'wb') as f:
                    f.write(pdf_file['bytes'] if isinstance(pdf_file, dict) else pdf_file)

    print(f"Raw dataset downloaded and saved to: {RAW_DATA_PATH}")

if __name__ == "__main__":
    get_raw_data()
