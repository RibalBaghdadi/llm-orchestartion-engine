# router/router.py

class Router:
    """
    Rule-based router that decides the handling route for a query.
    Rules:
      1. Math symbol/digit -> 'tool'
      2. Short query (< 15 chars) -> 'small_model'
      3. Else -> 'rag'
    """
    
    def route(self, query: str) -> str:
        query_strip = query.strip()
        
        # 1. Math check
        math_symbols = ["+", "-", "*", "/", "=", "^", "%"]
        has_math_symbol = any(sym in query_strip for sym in math_symbols)
        has_digit = any(char.isdigit() for char in query_strip)
        
        if has_math_symbol or has_digit:
            return "tool"
            
        # 2. Length check
        if len(query_strip) < 15:
            return "small_model"
            
        return "rag"

