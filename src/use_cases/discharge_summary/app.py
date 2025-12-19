
from common.rag_chain import build_rag_chain

def run_discharge_rag(retriever):
    qa = build_rag_chain(retriever)
    return qa.run("Summarize discharge instructions for diabetes patients")
