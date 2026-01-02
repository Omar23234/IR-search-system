from flask import Flask, request, jsonify, send_from_directory
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import time
import os

app = Flask(__name__)

documents = [
    "Information retrieval is the process of obtaining resources relevant to an information need.",
    "The Boolean model is a classic retrieval model in IR.",
    "Vector Space Model represents documents as vectors for ranking.",
    "Precision and Recall are common evaluation metrics.",
    "Tokenization and Indexing are part of the IR pipeline."
]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(documents)

@app.route("/")
def home():
    return send_from_directory(os.getcwd(), "index.html")

@app.route("/search", methods=["POST"])
def search():
    query = request.json["query"]

    start_time = time.time()
    query_vec = vectorizer.transform([query])
    scores = cosine_similarity(query_vec, tfidf_matrix).flatten()
    end_time = time.time()

    results = []
    for i, score in enumerate(scores):
        if score > 0:
            results.append({
                "document": documents[i],
                "score": round(float(score), 4)
            })

    return jsonify({
        "time": round(end_time - start_time, 6),
        "count": len(results),
        "results": sorted(results, key=lambda x: x["score"], reverse=True)
    })

@app.route("/<path:filename>")
def serve_files(filename):
    return send_from_directory(os.getcwd(), filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

