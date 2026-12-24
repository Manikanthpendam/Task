"""
Spam/Ham NLP and Text Embeddings Project
Run: py main.py

The script downloads the public SMS Spam Collection dataset the first time
if dataset/SMSSpamCollection is not present.
"""

from pathlib import Path
import re
import zipfile
from urllib.request import urlretrieve

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "dataset"
OUTPUT_DIR = BASE_DIR / "outputs"
DATA_FILE = DATA_DIR / "SMSSpamCollection"
DATA_URL = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"


def download_dataset():
    """Download and extract the SMS Spam Collection dataset."""
    DATA_DIR.mkdir(exist_ok=True)
    if DATA_FILE.exists():
        print("Dataset already exists.")
        return

    zip_path = DATA_DIR / "sms_spam_collection.zip"
    print("Downloading SMS Spam Collection dataset...")
    urlretrieve(DATA_URL, zip_path)

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(DATA_DIR)

    zip_path.unlink(missing_ok=True)
    print("Dataset downloaded and extracted.")


def load_dataset():
    """Read the tab-separated dataset and give columns clear names."""
    data = pd.read_csv(
        DATA_FILE,
        sep="\t",
        header=None,
        names=["label", "message"],
        encoding="utf-8"
    )
    return data


def clean_text(text):
    """Lowercase text and remove URLs, punctuation, and extra spaces."""
    text = str(text).lower()
    text = re.sub(r"http\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)
    download_dataset()

    df = load_dataset()
    df["cleaned_message"] = df["message"].apply(clean_text)
    df["tokens"] = df["cleaned_message"].apply(lambda text: text.split())

    print("\n--- Dataset preview ---")
    print(df.head())
    print("\nDataset shape:", df.shape)
    print("\nLabel counts:\n", df["label"].value_counts())

    # 1. Bag of Words
    bow_vectorizer = CountVectorizer()
    bow_matrix = bow_vectorizer.fit_transform(df["cleaned_message"])
    print("\nBOW matrix shape:", bow_matrix.shape)

    # 2. TF-IDF
    tfidf_vectorizer = TfidfVectorizer(max_features=5000)
    tfidf_matrix = tfidf_vectorizer.fit_transform(df["cleaned_message"])
    print("TF-IDF matrix shape:", tfidf_matrix.shape)

    # 3. Semantic embeddings
    print("\nLoading sentence embedding model (first run may take a few minutes)...")
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(
        df["cleaned_message"].tolist(),
        show_progress_bar=True,
        convert_to_numpy=True
    )
    print("Embedding matrix shape:", embeddings.shape)

    # Save processed data and vector representations
    df.to_csv(OUTPUT_DIR / "processed_messages.csv", index=False)
    np.save(OUTPUT_DIR / "bow_vectors.npy", bow_matrix.toarray())
    np.save(OUTPUT_DIR / "tfidf_vectors.npy", tfidf_matrix.toarray())
    np.save(OUTPUT_DIR / "text_embeddings.npy", embeddings)

    # Save embedding values with message labels for easier inspection
    embedding_columns = [f"dim_{i+1}" for i in range(embeddings.shape[1])]
    embedding_df = pd.DataFrame(embeddings, columns=embedding_columns)
    embedding_df.insert(0, "label", df["label"].values)
    embedding_df.insert(1, "message", df["message"].values)
    embedding_df.to_csv(OUTPUT_DIR / "text_embeddings.csv", index=False)

    # Show similarity between the first two messages as an example
    if len(embeddings) >= 2:
        similarity = cosine_similarity(
            embeddings[0:1], embeddings[1:2]
        )[0][0]
        print(f"\nCosine similarity between first two messages: {similarity:.4f}")

    print("\nProject completed successfully.")
    print("Check the outputs folder for CSV and NumPy files.")


if __name__ == "__main__":
    main()
