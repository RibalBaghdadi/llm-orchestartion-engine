# tools/tools.py
import ast
import operator as op
import re

# Safe AST operators
OPERATORS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.USub: op.neg
}

def _eval_node(node):
    """Safely evaluates an AST node."""
    if isinstance(node, ast.Constant): # Python 3.8+
        return node.value
    elif isinstance(node, ast.Num): # Python < 3.8 fallback
        return node.n
    elif isinstance(node, ast.BinOp):
        return OPERATORS[type(node.op)](_eval_node(node.left), _eval_node(node.right))
    elif isinstance(node, ast.UnaryOp):
         return OPERATORS[type(node.op)](_eval_node(node.operand))
    else:
        raise TypeError(f"Unsupported node type: {type(node).__name__}")

def calculator_tool(expression: str) -> str:
    """
    Evaluates basic mathematics Safely using AST parsing.
    Supported: +, -, *, /, **, negations
    """
    try:
        # Securely extract only the math expression from text questions
        # Matches a number followed by any sequence of math operators and digits
        match = re.search(r'[0-9]+[\s\+\-\*\/\.\(\)\*\*0-9]*', expression)
        if match:
            expression = match.group(0).strip()
            # remove trailing question marks if any matched
            expression = expression.rstrip('?')

        expr_node = ast.parse(expression, mode='eval').body
        result = _eval_node(expr_node)
        return str(result)
    except Exception as e:
        return f"Error: Invalid or unsupported math expression ({e})"

def tool_selector(route: str, query: str) -> str:
    """
    Decides which tool to execute based on the pipeline route decision.
    If route is 'tool', executes the calculator with the query.
    """
    if route == "tool":
        # Extract/clean math string or treat query as the expression
        return calculator_tool(query)
    return "No tool executed (Route is not 'tool')"

