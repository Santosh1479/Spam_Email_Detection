import pandas as pd
import re
import string

CSV_PATH = "spam.csv"

def _normalize_text(s):
    s = str(s).lower()
    s = re.sub(r"http\S+", " ", s)
    s = s.translate(str.maketrans("", "", string.punctuation))
    s = re.sub(r"\s+", " ", s)
    s = s.strip()
    return s

def load_dataset(path=CSV_PATH):
    df = pd.read_csv(path, encoding="ISO-8859-1")
    if df.shape[1] >= 2:
        df = df.iloc[:, :2]
    df.columns = ["label", "message"]
    df = df.dropna()
    df["text"] = df["message"].apply(_normalize_text)
    df["target"] = df["label"].apply(lambda x: 1 if str(x).strip().lower().startswith("s") else 0)
    X = df["text"].values
    y = df["target"].values
    return X, y
