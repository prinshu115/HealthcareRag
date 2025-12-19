
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI

def build_rag_chain(retriever):
    llm = OpenAI(temperature=0)
    return RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff"
    )
