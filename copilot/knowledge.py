"""Help-center chunking and Pinecone document-index retrieval."""
import os
from pathlib import Path
from langchain_core.documents import Document

def load_help_pages(folder="data/help"):
    out=[]
    for p in sorted(Path(folder).glob("*.md")):
        text=p.read_text(encoding="utf-8"); title=next((x[2:].strip() for x in text.splitlines() if x.startswith("# ")),p.stem)
        out.append(Document(text,metadata={"file":p.name,"title":title}))
    return out

def split_pages(pages,max_chars=800):
    if max_chars<1: raise ValueError("max_chars must be positive")
    out=[]; overlap=min(80,max_chars//8)
    for page in pages:
        heading=page.metadata["title"]; body=[]
        def flush():
            text="\n".join(body).strip(); body.clear()
            while text:
                cut=min(len(text),max_chars)
                if cut<len(text):
                    b=text.rfind(" ",0,cut)
                    if b>=max_chars//2: cut=b
                part=text[:cut].strip()
                if part: out.append(Document(part,metadata={**page.metadata,"heading":heading,"source":f"{page.metadata['title']} › {heading}"}))
                if cut==len(text): break
                text=text[max(1,cut-overlap):].lstrip()
        for line in page.page_content.splitlines():
            if line.startswith("## "): flush(); heading=line[3:].strip()
            elif not line.startswith("# "): body.append(line)
        flush()
    return out

def _index(client,collection):
    return client.Index(name=collection)

def build_index(client,embeddings=None,collection="quickbasket-help",folder="data/help"):
    ns=os.getenv("PINECONE_NAMESPACE","default"); chunks=split_pages(load_help_pages(folder))
    docs=[{"_id":f"help-{i}","chunk_text":d.page_content,**d.metadata} for i,d in enumerate(chunks)]
    _index(client,collection).documents.upsert(namespace=ns,documents=docs)
    return {"pages":len(load_help_pages(folder)),"chunks":len(chunks)}

class HelpSearch:
    def __init__(self,client,embeddings=None,collection="quickbasket-help",min_score=.6):
        self.index=_index(client,collection); self.namespace=os.getenv("PINECONE_NAMESPACE","default"); self.min_score=min_score
    def search(self,query):
        try:
            response=self.index.documents.search(namespace=self.namespace,top_k=3,score_by=[{"type":"text","fields":["chunk_text"],"query":query}],include_fields=["chunk_text","file","title","heading","source"])
            hits=getattr(response,"result",response); hits=getattr(hits,"hits",hits.get("hits",[]) if isinstance(hits,dict) else [])
            results=[]
            for h in hits:
                fields=getattr(h,"fields",None) or h.get("fields",{}) if isinstance(h,dict) else {}
                score=getattr(h,"_score",None) if not isinstance(h,dict) else h.get("_score",0)
                results.append({"text":fields.get("chunk_text",""),"source":fields.get("source",""),"file":fields.get("file",""),"score":score})
            if not results or results[0]["score"]<self.min_score:return {"found":False,"results":[],"error":None}
            return {"found":True,"results":results,"error":None}
        except Exception:return {"found":False,"results":[],"error":"Pinecone help index unavailable. Please try again or contact our team."}

def rebuild(directory="data/help"):
    from .config import get_vector_client
    r=build_index(get_vector_client(),None,os.getenv("PINECONE_INDEX_NAME","quickbasket-help"),directory)
    return r["pages"],r["chunks"]