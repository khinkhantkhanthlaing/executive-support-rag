
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
import numpy as np
import csv
import os

# Singleton for FAISS vector store
faiss_index = None
documents = []

metadata_store = []

def get_embeddings():
	return GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")

def get_faiss():
	global faiss_index
	if faiss_index is None:
		# Delay FAISS creation until there is at least one document
		faiss_index = None
	return faiss_index

def ingest_document(text, metadata):
	"""Ingest a document: split, embed, store in FAISS and metadata store."""
	splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
	chunks = splitter.split_text(text)
	if not chunks:
		return  # Skip ingestion if no content
	global faiss_index
	if faiss_index is None:
		# First ingestion: create FAISS index with these chunks
		faiss_index = FAISS.from_texts(chunks, get_embeddings())
		ids = list(range(len(chunks)))
	else:
		ids = faiss_index.add_texts(chunks)
	for i, chunk in enumerate(chunks):
		documents.append(chunk)
		metadata_store.append({**metadata, "faiss_id": ids[i]})
 
def retrieve(query, filters=None, top_k=5):
	"""Retrieve relevant chunks using filters and FAISS."""
	faiss = get_faiss()
	embedding = get_embeddings().embed_query(query)
	D, I = faiss.index.search(np.array([embedding]), top_k)
	results = []
	for idx in I[0]:
		if idx < len(metadata_store):
			meta = metadata_store[idx]
			if filters:
				match = all(meta.get(k) == v for k, v in filters.items() if v)
				if not match:
					continue
			results.append({"text": documents[idx], "metadata": meta})
	return results

def clean_summary(text):
    """Remove markdown headings, bold, and extra newlines for frontend display."""
    import re
    text = re.sub(r"\*\*.*?\*\*", "", text)  # Remove bold
    text = re.sub(r"^#+\s*", "", text, flags=re.MULTILINE)  # Remove headings
    text = text.replace("\n", " ").strip()
    return text

def summarize(texts):
    """Summarize a list of texts using Gemini 2.5 Flash, outputting a single smooth paragraph."""
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    prompt = (
        "Summarize the following incident reports in a single, concise paragraph. "
        "Do not use headings, bullet points, or lists. Write in a smooth, natural style for a business audience:\n"
        + "\n".join(texts)
    )
    summary_msg = llm.invoke(prompt)
    summary_text = summary_msg.content if hasattr(summary_msg, "content") else str(summary_msg)
    return clean_summary(summary_text)

def cluster_issues(texts, n_clusters=3):
	"""Cluster issues using embeddings and k-means."""
	from sklearn.cluster import KMeans
	embeddings = [get_embeddings().embed_query(t) for t in texts]
	kmeans = KMeans(n_clusters=min(n_clusters, len(texts)))
	labels = kmeans.fit_predict(embeddings)
	clusters = {i: [] for i in range(n_clusters)}
	for label, text in zip(labels, texts):
		clusters[label].append(text)
	return clusters


def ingest_from_csv(csv_path="./DataSample/TicketData.csv", max_rows=100):
    """Ingest up to max_rows documents from a CSV file."""
    if not os.path.exists(csv_path):
        print(f"CSV file not found: {csv_path}")
        return
    with open(csv_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for i, row in enumerate(reader):
            if i >= max_rows:
                break
            text = row.get("Body", "")
            metadata = {
                "department": row.get("Department", ""),
                "priority": row.get("Priority", ""),
                "tags": row.get("Tags", "")
            }
            ingest_document(text, metadata)

# Automatically ingest up to 100 rows from the CSV on startup
ingest_from_csv()