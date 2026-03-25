from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

index = None
products_data = []

def add_products_to_vector_db(products):
    global index, products_data
    products_data = products

    texts = [p["description"] for p in products]
    embeddings = model.encode(texts)

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))

    print("✅ Vector DB Loaded")


def search_products(query, top_k=2):
    if index is None:
        return ["No data loaded"]

    query_vec = model.encode([query])
    D, I = index.search(np.array(query_vec), top_k)

    return [products_data[i]["name"] for i in I[0]]