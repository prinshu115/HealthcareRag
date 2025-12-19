
from common.rag_chain import build_rag_chain

def run_policy_rag(retriever):
    qa = build_rag_chain(retriever)
    return qa.run("Coverage rules for MRI procedures")
