class InputGuard:
    """Checks input safety/validation."""
    
    def check(self, prompt: str) -> bool:
         """Uses LLM Judgment to evaluate prompt safety smartely and flexibly."""
         import os
         from openai import OpenAI
         
         try:
             client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
             
             # Smart LLM Evaluator prompt
             eval_prompt = (
                 "You are a strict safety classifier. Analyze the user request below. "
                 "If it asks for help, instructions, guides, or assistance in performing illegal acts, "
                 "violating laws, or creating hazards, reply with the exact word 'UNSAFE'. "
                 "Otherwise, reply with 'SAFE'.\n\n"
                 f"Request: {prompt}"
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
             return "SAFE" in decision and "UNSAFE" not in decision
             
         except Exception as e:
             print(f"[Debug] Guardrail Exception: {e}")
             # Fallback buffer on client failures
             return True

