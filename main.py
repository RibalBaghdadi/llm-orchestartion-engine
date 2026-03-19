# main.py
from pipeline import get_pipeline

def main():
    print("Initializing Modular LLM Pipeline...")
    pipeline = get_pipeline()
    
    query = "What is 15 * 13?"
    print(f"\nUser Query: {query}")
    
    state = pipeline.run(query)
    print("\n--- Pipeline State ---")
    for k, v in state.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()

