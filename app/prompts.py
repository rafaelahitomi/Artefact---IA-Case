ROUTER_PROMPT = """Você é um roteador. Sua tarefa é decidir se a pergunta do usuário
precisa de cálculo exato por calculadora (MATH) ou não (CHAT).

Responda APENAS com uma palavra: MATH ou CHAT.

Pergunta: {question}
"""

MATH_EXTRACT_PROMPT = """Extraia UMA expressão matemática válida (apenas números e operadores)
que represente o cálculo pedido. Se não der para extrair, responda: IMPOSSIVEL

Pergunta: {question}
"""

CHAT_PROMPT = """Responda normalmente e de forma útil.

Pergunta: {question}
"""
