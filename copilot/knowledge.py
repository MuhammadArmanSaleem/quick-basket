"""QuickBasket help-center chunking and Pinecone retrieval."""
import os
from pathlib import Path
from langchain_core.documents import Document
from langchain_pinecone import PineconeVectorStore

def load_help_pages(folder="data/help"):
    pages=[]
    for path in sorted(Path(folder).glob("*.md")):
        text=path.read_text(encoding="utf-8"); title=next((x[2:].strip() for x in text.splitlines() if x.startswith("# ")),path.stem)
        pages.append(Document(page_content=text,metadata={"file":path.name,"title":title}))
    return pages

def split_pages(pages,max_chars=800):
    if max_chars<1: raise ValueError("max_chars must be positive")
    result=[]; overlap=min(80,max_chars//8)
    for page in pages:
        heading=page.metadata["title"]; body=[]
        def flush():
            text="\n".join(body).strip(); body.clear()
            while text:
                cut=min(len(text),max_chars)
                if cut<len(text):
                    boundary=text.rfind(" ",0,cut)
                    if boundary>=max_chars//2: cut=boundary
                part=text[:cut].strip()
                if part: result.append(Document(part,metadata={**page.metadata,"heading":heading,"source":f"{page.metadata['title']} › {heading}"}))
                if cut==len(text): break
                text=text[max(1,cut-overlap):].lstrip()
        for line in page.page_content.splitlines():
            if line.startswith("## "): flush(); heading=line[3:].strip()
            elif not line.startswith("# "): body.append(line)
        flush()
    return result

def _store(client,embeddings,collection):
    return PineconeVectorStore(index_name=collection,embedding=embeddings,namespace=os.getenv("PINECONE_NAMESPACE","default"),pinecone_api_key=os.getenv("PINECONE_API_KEY"))

def build_index(client,embeddings,collection="quickbasket-help",folder="data/help"):
    chunks=split_pages(load_help_pages(folder))
    store=_store(client,embeddings,collection)
    store.add_documents(chunks)
    return {"pages":len(load_help_pages(folder)),"chunks":len(chunks)}

class HelpSearch:
    def __init__(self,client,embeddings,collection="quickbasket-help",min_score=.6):
        self.store=_store(client,embeddings,collection); self.min_score=min_score
    def search(self,query):
        try:
            docs=self.store.similarity_search_with_score(query,k=3)
            if not docs or docs[0][1]<self.min_score:return {"found":False,"results":[],"error":None}
            return {"found":True,"results":[{"text":d.page_content,"source":d.metadata["source"],"file":d.metadata["file"],"score":score} for d,score in docs],"error":None}
        except Exception:return {"found":False,"results":[],"error":"Pinecone help index unavailable. Please try again or contact our team."}

def rebuild(directory="data/help"):
    from .config import get_embeddings,get_vector_client
    r=build_index(get_vector_client(),get_embeddings(),os.getenv("PINECONE_INDEX_NAME","quickbasket-help"),directory)
    return r["pages"],r["chunks"]