from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


def build_chain():
    """Build and return the LCEL chain (prompt -> LLM -> parser)."""
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful {role}. Answer clearly and concisely."),
            ("human", "{question}"),
        ]
    )
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    parser = StrOutputParser()
    chain = prompt | llm | parser
    return chain


def run_chat():
    """Run an interactive terminal chat loop using the LCEL chain."""
    chain = build_chain()

    print("=" * 45)
    print("       LangChain LCEL Terminal Chatbot")
    print("=" * 45)

    role = input("Enter the assistant role (default: AI assistant): ").strip()
    if not role:
        role = "AI assistant"

    print(f"\nAssistant ready as: {role}")
    print("Type 'exit' or 'quit' to end the chat.\n")

    while True:
        question = input("You: ").strip()

        if not question:
            continue

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        answer = chain.invoke({"role": role, "question": question})
        print(f"Bot: {answer}\n")


if __name__ == "__main__":
    load_dotenv()
    run_chat()