
import os
import pandas as pd
from bertopic import BERTopic
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import CountVectorizer
from umap import UMAP
import nltk

file = "2025ds.csv"
OUTPUT_DIR = r"C:\Users\Dik_or\Desktop\bertopic_results"

df = pd.read_csv(file, encoding="utf-8")
documents = df["Lemmatized"].dropna().astype(str).tolist()
documents = [doc.strip() for doc in documents if doc.strip()]

nltk.download("stopwords", quiet=True)
from nltk.corpus import stopwords
my_stopwords = stopwords.words("russian")
vectorizer_model = CountVectorizer(stop_words=my_stopwords)

umap_model = UMAP(
    n_neighbors=10,
    n_components=3,
    min_dist=0.0,
    metric="cosine",
    random_state=13
)

import torch
device = "cuda" if torch.cuda.is_available() else "cpu"
sentence_model = SentenceTransformer(
    "paraphrase-multilingual-mpnet-base-v2",
    device=device
)

topic_model = BERTopic(
    embedding_model=sentence_model,
    vectorizer_model=vectorizer_model,
    umap_model=umap_model,
    calculate_probabilities=True,
    verbose=True
)

topics, probs = topic_model.fit_transform(documents)

topic_info = topic_model.get_topic_info()
print(topic_info)
print(topic_model.get_topic(0))
print(topic_model.get_representative_docs(0))
print(topic_model.get_topic(4))

fig_topics = topic_model.visualize_topics()
fig_topics.write_html(os.path.join(OUTPUT_DIR, "ria_topic_map.html"))

topic_model.visualize_hierarchy().write_html(
    os.path.join(OUTPUT_DIR, "ria_topic_hierarchy.html")
)

hierarchical_topics = topic_model.hierarchical_topics(documents)
topic_model.visualize_hierarchy(hierarchical_topics=hierarchical_topics).write_html(
    os.path.join(OUTPUT_DIR, "ria_topic_hierarchy_custom.html")
)

topic_model.reduce_topics(documents, nr_topics=20)
print(topic_model.get_topic_info())
print(topic_model.get_topic(3))

topic_model.visualize_topics().write_html(
    os.path.join(OUTPUT_DIR, "ria_topic_map_20.html")
)
fig4 = topic_model.visualize_barchart(width=280, height=330, top_n_topics=20, n_words=20)
fig4.write_html(os.path.join(OUTPUT_DIR, "ria_topic_20wordBars.html"))

fig5 = topic_model.visualize_heatmap(n_clusters=9)
fig5.write_html(os.path.join(OUTPUT_DIR, "ria_topic_20corr.html"))

