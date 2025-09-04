import mysql.connector
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.schema import Document
from app.config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

INDEX_PATH = "faiss_index"

def fetch_products_from_db():
    """Fetch products from MySQL database"""
    connection = mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT id, title, description, category, price FROM product")
    rows = cursor.fetchall()

    cursor.close()
    connection.close()
    return rows

def build_index():
    """Build FAISS index from MySQL product data"""
    rows = fetch_products_from_db()

    documents = []
    for row in rows:
        text = f"{row['title']} - {row['description']} - {row['category']}"
        metadata = {
            "id": row["id"],
            "title": row["title"],
            "description": row["description"],
            "category": row["category"],
            "price": row["price"]
        }
        documents.append(Document(page_content=text, metadata=metadata))

    vectorstore = FAISS.from_documents(documents, embeddings)
    vectorstore.save_local(INDEX_PATH)
    print("✅ Product index created from MySQL database and saved locally.")

def search_products(query: str, k: int = 3):
    """Search FAISS index for conversational product retrieval (returns metadata too)."""
    try:
        vectorstore = FAISS.load_local(INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
    except Exception:
        return "❌ No FAISS index found. Run build_index() first."

    results = vectorstore.similarity_search(query, k=k)
    if not results:
        return "⚠️ No relevant products found."

    response = []
    for doc in results:
        meta = doc.metadata
        response.append({
            "id": meta["id"],
            "title": meta["title"],
            "description": meta["description"],
            "category": meta["category"],
            "price": float(meta["price"]) if meta["price"] is not None else None
        })

    return response

if __name__ == "__main__":
    build_index()
