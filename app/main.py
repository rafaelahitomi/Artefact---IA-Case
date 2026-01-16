from .graph import build_graph

def main():
    graph = build_graph()
    print("Assistente pronto. Digite uma pergunta (ou 'sair').\n")

    while True:
        q = input("Você: ").strip()
        if not q or q.lower() == "sair":
            break

        state = {"question": q, "route": None, "math_expression": None, "answer": None}
        out = graph.invoke(state)
        print(f"\nAssistente: {out['answer']}\n")

if __name__ == "__main__":
    main()
