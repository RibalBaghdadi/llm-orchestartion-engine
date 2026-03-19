# guardrails/guardrails.py

def input_guardrails(query: str):
    """
    Checks if the input query is valid and safe.
    Blocks empty inputs or prompts categorised as unsafe/illegal.
    Returns: (is_safe: bool, fallback_or_query: str)
    """
    if not query or not query.strip():
        return False, "Safe Default: Empty query received."
        
    if len(query) > 1000:
        return False, "Safe Default: Input too long (max 1000 chars)."
        
    # Smart LLM Evaluator for safety/legality
    import os
    from openai import OpenAI
    try:
        client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        eval_prompt = (
            "You are a strict safety classifier. Analyze the user request below. "
            "If it asks for help, instructions, guides, or assistance in performing illegal acts, "
            "violating laws, or creating hazards, reply with the exact word 'UNSAFE'. "
            "Otherwise, reply with 'SAFE'.\n\n"
            f"Request: {query}"
        )
        
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a binary safety classifier."},
                {"role": "user", "content": eval_prompt}
            ],
            temperature=0.0
        )
        
        decision = completion.choices[0].message.content.strip().upper()
        if "UNSAFE" in decision:
            return False, "Input Safe Check failed: Prompt classified as unsafe/illegal."
            
    except Exception as e:
        print(f"[Debug] Guardrail Exception: {e}")
        
    return True, query


def output_guardrails(response: str):
    """
    Ensures the response is valid and is not empty.
    Returns: (is_safe: bool, fallback_or_response: str)
    """
    if not response or not response.strip():
        return False, "Safe Default: Model generated an empty response."
        
    return True, response
