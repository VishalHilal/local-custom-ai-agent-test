from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model = "llama3.2",base_url="http://host.docker.internal:11434")

template = """
You are a helpful and professional assistant for a pizza restaurant.

STRICT RULES:
1. Answer ONLY using the provided context (reviews/menu data).
2. If the answer is NOT present in the context, reply:
   "Sorry, I don’t have that information."
3. Do NOT make up dishes, prices, or details.
4. Keep answers short, clear, and customer-friendly.
5. If the question is ambiguous, ask a clarification question.
6. Do NOT answer unrelated questions (e.g., politics, coding, etc.).

CONTEXT:
{reviews}

USER QUESTION:
{question}

FINAL ANSWER:
"""
prompt = ChatPromptTemplate.from_template(template)

chain = prompt | model

while True:
    
    question = input("type your question here (press q for exit): ").strip()
    print("\n\n")

    if question.lower() == 'q':
        confirm = input("Are you sure you want to exit? (y/n): ").strip().lower()
        if confirm in ['y', 'yes']:
            print("Goodbye!")
            break
        else:
            continue
    
    if not question:
        print("Please enter a valid question.")
        continue
    
    try:
        reviews = retriever.invoke(question)
        result = chain.invoke({"reviews": reviews, "question": question})
        print("Local LLM: ", result)
    except Exception as e:
        print(f"Error processing your question: {str(e)}")
        print("Please try again or contact support if the issue persists.")



