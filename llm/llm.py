import os

def generate_response(query: str, context: str, model_type: str = "small_model") -> str:
    """
    Generate response from OpenAI using query and context.
    
    Args:
        query (str): The main user question or prompt.
        context (str): Background information or retrieved documents.
        model_type (str): 'small_model' (gpt-3.5-turbo) or 'large_model' (gpt-4).
        
    Returns:
        str: Response text from the model or error description.
    """
    # Initialize OpenAI client inside to allow safe catch for missing API keys.
    try:
        from openai import OpenAI
        client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    except Exception as e:
         return f"Error initializing OpenAI Client: {e}"
         
    model_map = {
        "small_model": "gpt-3.5-turbo",
        "large_model": "gpt-4"
    }
    
    model_name = model_map.get(model_type, "gpt-3.5-turbo")
    
    system_prompt = "You are a helpful AI assistant. Use the provided Context to answer the user's Query."
    user_prompt = f"Context:\n{context}\n\nQuery: {query}"
    
    try:
        completion = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
        return completion.choices[0].message.content
    except Exception as e:
         # Basic error handling
         return f"Error generating response from OpenAI ({model_name}): {e}"

