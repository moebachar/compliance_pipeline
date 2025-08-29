import ollama

def chat_with_mistral(prompt):
    """Send a prompt to Mistral via Ollama and return the response."""
    try:
        response = ollama.chat(
            model='phi:2.7b',
            messages=[
                {'role': 'user', 'content': prompt}
            ]
        )
        return response['message']['content']
    
    except ollama.ResponseError as e:
        return f"Error: {e}"
    except Exception as e:
        return f"Error: Could not connect to Ollama. Make sure it's running. ({e})"

def main():
    print("Phi Chat via Ollama (Low RAM Mode)")
    print("-" * 40)
    
    while True:
        user_input = input("\nEnter your prompt (or 'quit' to exit): ")
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not user_input.strip():
            print("Please enter a valid prompt.")
            continue
        
        print("\nThinking...")
        response = chat_with_mistral(user_input)
        print(f"\nMistral: {response}")

if __name__ == "__main__":
    main()