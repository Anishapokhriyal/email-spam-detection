import os
import shutil

from config import RAW_DATA_DIR, DATA_DIR


def main():
    os.makedirs(RAW_DATA_DIR, exist_ok=True)
    os.makedirs(DATA_DIR, exist_ok=True)
    print("Data directory structure is ready.")
    print("Place raw email CSV files into data/raw/ and run train.py to produce artifacts.")


if __name__ == "__main__":
    main()
