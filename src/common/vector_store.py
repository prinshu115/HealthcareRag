
from langchain.vectorstores import Chroma
from langchain.embeddings.openai import OpenAIEmbeddings

def build_vector_store(documents, persist_dir):
    embeddings = OpenAIEmbeddings()
    return Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=persist_dir
    )
