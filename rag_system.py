import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class MiniRAG:
    def __init__(self, docs_path='docs/'):
        self.docs_path = docs_path
        self.passages = []
        self.metadata = []
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.tfidf_matrix = None

    def preprocess(self, text):
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        return " ".join(text.split())

    def load_and_index(self):
        """Reads the txt files you just created and builds the index."""
        if not os.path.exists(self.docs_path):
            print(f"Error: {self.docs_path} folder not found!")
            return

        for filename in os.listdir(self.docs_path):
            if filename.endswith('.txt'):
                with open(os.path.join(self.docs_path, filename), 'r') as f:
                    content = f.read()
                    
                    self.passages.append(content)
                    self.metadata.append(filename)
        
        processed = [self.preprocess(p) for p in self.passages]
        self.tfidf_matrix = self.vectorizer.fit_transform(processed)
        print(f"Indexed {len(self.passages)} documents successfully.")

    def query(self, user_question, debug=False):
        processed_query = self.preprocess(user_question)
        query_vec = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        best_idx = similarities.argmax()
        
        score = similarities[best_idx]
        best_passage = self.passages[best_idx]
        source = self.metadata[best_idx]

        # --- STRICT VALIDATION LOGIC ---
        # Define 'Noise' words to ignore
        noise = {'what', 'is', 'the', 'for', 'does', 'have', 'how', 'do', 'i', 'a', 'of', 'to'}
        
        # Extract 'Content Words' (the actual subjects)
        query_keywords = [w for w in processed_query.split() if w not in noise]
        
        # Check which specific words from the question exist in the document
        processed_doc = self.preprocess(best_passage)
        matches = [w for w in query_keywords if w in processed_doc]
        
        # STRICT RULE: At least 70% of your keywords must match.
        match_ratio = len(matches) / len(query_keywords) if query_keywords else 0
        
        if match_ratio < 0.7:
            return "I'm sorry, I cannot find information about that specific product or subject in my records.", "None"

        # --- EXTRACTION ---
        sentences = best_passage.split('.')
        best_sentence = sentences[0]
        max_overlap = -1
        
        for s in sentences:
            s_clean = self.preprocess(s)
            overlap = sum(1 for w in query_keywords if w in s_clean)
            if overlap > max_overlap:
                max_overlap = overlap
                best_sentence = s.strip()

        if debug:
            print(f"\n[DEBUG] Score: {score:.4f} | Match Ratio: {match_ratio:.2f} | Matched: {matches}")

        return f"{best_sentence}.", source

if __name__ == "__main__":
    # Test Run
    rag = MiniRAG()
    rag.load_and_index()
    ans, src = rag.query("What is the warranty for UltraBlend 3000?", debug=True)
    print(f"\nAnswer: {ans}\nSource: {src}")