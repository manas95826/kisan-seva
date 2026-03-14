import json
from sentence_transformers import SentenceTransformer
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data import documents

model = SentenceTransformer("all-MiniLM-L6-v2")

output = []

for doc in documents:
    embedding = model.encode(doc["text"]).tolist()
    output.append({
        "text": doc["text"],
        "embedding": embedding
    })

with open("embeddings.json", "w") as f:
    json.dump(output, f)

print("Embeddings exported!")