import sys
sys.stdout.reconfigure(encoding='utf-8')

import pandas as pd
import os
from sklearn.model_selection import train_test_split

INPUT_PATH = "data/raw/unsw_nb15.csv"
OUTPUT_DIR = "data/processed"


def preprocess():
    print("Preprocessing started")

    if not os.path.exists(INPUT_PATH):
        print("Dataset NOT FOUND")
        return

    df = pd.read_csv(INPUT_PATH)
    print("Dataset loaded:", df.shape)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    train, test = train_test_split(df, test_size=0.2, random_state=42)

    train.to_csv(f"{OUTPUT_DIR}/train.csv", index=False)
    test.to_csv(f"{OUTPUT_DIR}/test.csv", index=False)

    print("Train/Test datasets created successfully")


preprocess()
