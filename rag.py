from pathlib import Path

import pandas as pd
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

BASE_DIR = Path(__file__).resolve().parent
FILES = {"Class A": "class_a.csv", "Class B": "class_b.csv"}


def build_chatbot():
    texts = []

    for class_name, filename in FILES.items():
        csv_path = BASE_DIR / filename
        df = pd.read_csv(csv_path)

        for _, row in df.iterrows():
            details = ", ".join(f"{column}: {row[column]}" for column in df.columns)
            texts.append(f"{class_name} student - {details}")

    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    store = InMemoryVectorStore.from_texts(texts, embedding=embeddings)

    llm = ChatOllama(model="llama3.2", temperature=0)
    prompt = ChatPromptTemplate.from_template(
        "You are a college assistant. Answer only from the student data below.\n"
        "If the answer is not in the data, say you don't know.\n\n"
        "Student data:\n{context}\n\nQuestion: {question}"
    )
    chain = prompt | llm | StrOutputParser()

    def answer_question(question):
        found = store.similarity_search(question, k=5)
        context = "\n".join(doc.page_content for doc in found)
        return chain.invoke({"context": context, "question": question})

    return len(texts), answer_question


def run_cli():
    student_count, answer_question = build_chatbot()
    print("Total students loaded:", student_count)
    print("\nStudent Bot - type 'exit' to stop")

    while True:
        question = input("\nYou: ")
        if question.lower() == "exit":
            break

        print("Bot:", answer_question(question))


if __name__ == "__main__":
    run_cli()
