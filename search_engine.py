import re
from collections import defaultdict

class SearchEngine:
    def __init__(self):
        self.documents = {}
        self.inverted_index = defaultdict(list)
        self.word_frequency = defaultdict(lambda: defaultdict(int))
        self.doc_count = 0
    
    def add_document(self, doc_id, text):
        self.documents[doc_id] = text
        words = re.findall(r'\b\w+\b', text.lower())
        unique_words = set(words)
        
        for word in unique_words:
            self.inverted_index[word].append(doc_id)
            self.word_frequency[word][doc_id] = words.count(word)
        
        self.doc_count += 1
    
    def calculate_tf_idf(self, word, doc_id):
        if word not in self.word_frequency or doc_id not in self.word_frequency[word]:
            return 0
        
        tf = self.word_frequency[word][doc_id]
        idf = 1.0
        if word in self.inverted_index:
            idf = self.doc_count / len(self.inverted_index[word])
        
        return tf * idf
    
    def search(self, query, top_n=5):
        query_words = re.findall(r'\b\w+\b', query.lower())
        scores = defaultdict(float)
        
        for word in query_words:
            if word in self.inverted_index:
                for doc_id in self.inverted_index[word]:
                    scores[doc_id] += self.calculate_tf_idf(word, doc_id)
        
        sorted_results = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return sorted_results[:top_n]
    
    def print_results(self, query):
        results = self.search(query)
        print(f"\nSearch results for: '{query}'")
        print("=" * 40)
        
        if not results:
            print("No results found")
            return
        
        for i, (doc_id, score) in enumerate(results, 1):
            print(f"{i}. Document {doc_id} (score: {score:.4f})")
            preview = self.documents[doc_id][:100] + "..."
            print(f"   {preview}\n")

def main():
    engine = SearchEngine()
    
    print("Search Engine and Ranking System")
    print("=" * 40)
    
    engine.add_document(1, "Python is a programming language used for web development and data science.")
    engine.add_document(2, "Machine learning algorithms analyze data to make predictions.")
    engine.add_document(3, "Web development involves creating websites and web applications.")
    engine.add_document(4, "Data science combines programming, statistics, and domain expertise.")
    engine.add_document(5, "Python and machine learning are popular in data science projects.")
    
    print("Added 5 documents to the index\n")
    
    engine.print_results("python programming")
    engine.print_results("data science")
    engine.print_results("web development")

if __name__ == "__main__":
    main()

