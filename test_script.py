from rag_system import MiniRAG

def run_evaluation():
    # Initialize and load documents
    rag = MiniRAG()
    rag.load_and_index()
    
    # The 5 specific queries from the test requirements
    test_queries = [
        "What is the President of India",
        "How do I schedule maintenance for UltraBlend 3000?",
        "How many paid leaves do employees get?",
        "How long do returns take to process refunds?",
        "Does SafeGrill have auto-shutoff?"
    ]
    
    print("\n" + "="*50)
    print("PRACTICAL TEST: MINI RAG EVALUATION")
    print("="*50)
    
    for i, query in enumerate(test_queries, 1):
        print(f"\nTEST QUERY {i}: {query}")
        
        # We run with debug=True to satisfy the 'Debug Mode' requirement
        answer, source = rag.query(query, debug=True)
        
        print(f"Answer (based on retrieved documents):")
        print(f"-> {answer}")
        print(f"Sources: {source}")
        print("-" * 30)

if __name__ == "__main__":
    run_evaluation()