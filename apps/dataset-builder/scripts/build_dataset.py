import os
import re
import pandas as pd
from datasets import Dataset

from config import CLEAN_DATA_PATH, CLEAN_DATA_DATASET

def build_dataset():
    rows = []

    print("Building dataset...")

    for filepath in os.listdir(CLEAN_DATA_PATH):
        print(f"Processing {filepath}")
        with open(os.path.join(CLEAN_DATA_PATH, filepath), "r") as file:
            for line in file:
                split = line.split(":")
                narrated_by = re.sub(r"Nar(r)?ated By ", "", split[0]).strip()
                narrator_name = re.sub(r'["\'“”‘’]', "", narrated_by)
                hadith = str.join(' ', split[1:]).strip()

                rows.append((narrator_name, hadith))

        print(f"Processing {filepath} completed")

    df = pd.DataFrame(columns=["narrated_by", "hadith"], data=rows)
    ds = Dataset.from_pandas(df)

    ds.push_to_hub(CLEAN_DATA_DATASET)

if __name__ == "__main__":
    build_dataset()