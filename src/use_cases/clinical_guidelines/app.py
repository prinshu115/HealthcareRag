
from common.rag_chain import build_rag_chain

def run_guidelines_rag(retriever):
    qa = build_rag_chain(retriever)
    return qa.run("What are first-line treatments for hypertension?")
