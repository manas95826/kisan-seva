from pathlib import Path
from qdrant_edge import EdgeShard, EdgeConfig, VectorDataConfig, Distance
from qdrant_edge import Point, UpdateOperation, Query, QueryRequest
from sentence_transformers import SentenceTransformer
from data import documents
import time

print("🚀 Starting Farmer Assistant...\n")

# Folder to store edge data
SHARD_DIR = "./qdrant_data"
Path(SHARD_DIR).mkdir(exist_ok=True)
print("📂 Storage directory ready.")

# Load embedding model
print("🧠 Loading embedding model (this may take time first run)...")
start = time.time()
model = SentenceTransformer("all-MiniLM-L6-v2")
print(f"✅ Model loaded in {round(time.time() - start, 2)} seconds\n")

VECTOR_NAME = "agri_vector"
VECTOR_DIM = 384  # MiniLM output dimension

print("⚙️ Configuring Qdrant Edge...")

config = EdgeConfig(
    vector_data={
        VECTOR_NAME: VectorDataConfig(
            size=VECTOR_DIM,
            distance=Distance.Cosine
        )
    }
)

print("📦 Initializing Edge shard...")
start = time.time()
edge = EdgeShard(SHARD_DIR, config)
print(f"✅ Edge shard initialized in {round(time.time() - start, 2)} seconds\n")

# Only index if directory is empty (prevents re-indexing every run)
if not any(Path(SHARD_DIR).iterdir()) or len(list(Path(SHARD_DIR).glob("*"))) <= 2:
    print("🔄 Converting documents to embeddings and indexing...")
    start = time.time()

    points = []

    for doc in documents:
        print(f"   ➜ Processing document ID {doc['id']}...")
        embedding = model.encode(doc["text"]).tolist()

        point = Point(
            id=doc["id"],
            vector={VECTOR_NAME: embedding},
            payload={"text": doc["text"]}
        )

        points.append(point)

    print("📥 Uploading points to Qdrant Edge...")
    edge.update(UpdateOperation.upsert_points(points))

    print(f"✅ Documents indexed in {round(time.time() - start, 2)} seconds\n")
else:
    print("📦 Existing index found. Skipping indexing.\n")


# Query function
def ask_question(question):
    print("🔎 Generating embedding...")
    query_vector = model.encode(question).tolist()

    print("📡 Searching in Qdrant Edge...")
    response = edge.query(
        QueryRequest(
            query=Query.Nearest(query_vector, using=VECTOR_NAME),
            limit=1,
            with_payload=True   # ✅ correct for your version
        )
    )

    print("✅ Search complete.")

    # Handle both possible response formats safely
    if hasattr(response, "points") and response.points:
        result = response.points[0]
    elif isinstance(response, list) and len(response) > 0:
        result = response[0]
    else:
        return "No relevant information found."

    if result.payload and "text" in result.payload:
        return result.payload["text"]
    else:
        return "Result found but payload missing."

if __name__ == "__main__":
    print("\n🌾 Farmer Assistant Ready! Type 'exit' to quit.\n")

    while True:
        user_input = input("Farmer: ")

        if user_input.lower() == "exit":
            break

        answer = ask_question(user_input)
        print("Assistant:", answer)
        print("-" * 50)

    print("💾 Closing Edge shard...")
    edge.close()
    print("👋 Goodbye!")