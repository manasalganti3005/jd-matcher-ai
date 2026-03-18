from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Tuple

class LocalMemoryStore:
    def __init__(self):
        self.documents = []
        self.metadata = []
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = None

    def add_documents(self, docs: List[str], metadatas: List[dict] = None):
        if metadatas is None:
            metadatas = [{}] * len(docs)
            
        self.documents.extend(docs)
        self.metadata.extend(metadatas)
        if self.documents:
            self.tfidf_matrix = self.vectorizer.fit_transform(self.documents)

    def search(self, query: str, top_k: int = 3) -> List[Tuple[str, dict, float]]:
        if not self.documents:
            return []
        query_vec = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        top_indices = similarities.argsort()[-top_k:][::-1]
        
        results = []
        for idx in top_indices:
            if similarities[idx] > 0.1:  # Threshold
                results.append((self.documents[idx], self.metadata[idx], similarities[idx]))
        return results

memory_store = LocalMemoryStore()
