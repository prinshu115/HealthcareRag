
from common.rag_chain import build_rag_chain

def run_literature_rag(retriever):
    qa = build_rag_chain(retriever)
    return qa.run("Recent findings on AI in radiology")
