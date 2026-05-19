import json
import pandas as pd
from sklearn.model_selection import train_test_split

class DataLoader:
    def __init__(self, data_path=None):
        self.data_path = data_path

    def load_csv(self, file_path, **kwargs):
        return pd.read_csv(file_path, **kwargs)

    def load_json(self, file_path, **kwargs):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def explore_data(self, df, target_column="label"):
        summary = {
            "rows": len(df),
            "columns": list(df.columns),
            "missing_values": df.isna().sum().to_dict(),
            "label_counts": df[target_column].value_counts().to_dict() if target_column in df else {},
        }
        return summary

    def get_train_test_split(self, df, feature_column="text", label_column="label", test_size=0.2, random_state=42):
        X = df[feature_column].astype(str)
        y = df[label_column].astype(str)
        return train_test_split(X, y, test_size=test_size, random_state=random_state, stratify=y)
