"""Help-centre chunking, indexing and retrieval."""
import os, re
from dataclasses import dataclass
from pathlib import Path
from .config import get_embeddings, get_vector_client
from langchain_core.documents import Document

@dataclass(frozen=True)
class HelpChunk:
    text: str; page: str; title: str; section: str

def load_chunks(directory='data/help', max_chars=800, overlap=80):
    chunks=[]
    for path in sorted(Path(directory).glob('*.md')):
        raw=path.read_text(encoding='utf-8'); lines=raw.splitlines()
        title=next((x[2:].strip() for x in lines if x.startswith('# ')),path.stem)
        section=title; body=[]
        def flush():
            nonlocal body
            text='\n'.join(body).strip()
            if not text: body=[]; return
            while len(text)>max_chars:
                cut=text[:max_chars]; split=max(cut.rfind(' '), max_chars)
                chunks.append(HelpChunk(cut[:split].strip(),path.name,title,section)); text=text[max(0,split-overlap):]
            chunks.append(HelpChunk(text,path.name,title,section)); body=[]
        for line in lines:
            if line.startswith('#'):
                flush(); section=line.lstrip('#').strip() or title
            else: body.append(line)
        flush()
    return chunks

def load_help_pages(folder='data/help'):
    pages=[]
    for path in sorted(Path(folder).glob('*.md')):
        text=path.read_text(encoding='utf-8')
        title=next((x[2:].strip() for x in text.splitlines() if x.startswith('# ')),path.stem)
        pages.append(Document(page_content=text, metadata={'file':path.name,'title':title}))
    return pages

def split_pages(pages, max_chars=800):
    out=[]
    for page in pages:
        lines=page.page_content.splitlines(); heading=page.metadata['title']; body=[]
        def flush():
            nonlocal body
            text='\n'.join(body).strip(); body=[]
            while text:
                part=text[:max_chars]; cut=max(part.rfind(' '),1) if len(text)>max_chars else len(text)
                part=text[:cut].strip(); out.append(Document(part,metadata={**page.metadata,'heading':heading,'source':f"{page.metadata['title']} › {heading}"}))
                text=text[max(0,cut-80):] if len(text)>cut else ''
        for line in lines:
            if line.startswith('## '): flush(); heading=line[3:].strip()
            else: body.append(line)
        flush()
    return out

def build_index(client, embeddings, collection='quickbasket_help', folder='data/help'):
    from qdrant_client.models import Distance, VectorParams, PointStruct
    chunks=split_pages(load_help_pages(folder));
    try: client.delete_collection(collection)
    except Exception: pass
    dim=int(os.getenv('EMBEDDING_DIM','768')); client.create_collection(collection,vectors_config=VectorParams(size=dim,distance=Distance.COSINE))
    vectors=embeddings.embed_documents([d.page_content for d in chunks])
    client.upsert(collection,[PointStruct(id=i,vector=v,payload={'text':d.page_content,**d.metadata}) for i,(d,v) in enumerate(zip(chunks,vectors))])
    return {'pages':len(load_help_pages(folder)),'chunks':len(chunks)}

class HelpSearch:
    def __init__(self,client,embeddings,collection='quickbasket_help',min_score=0.6): self.client=client; self.embeddings=embeddings; self.collection=collection; self.min_score=min_score
    def search(self,query):
        try:
            hits=self.client.search(self.collection,query_vector=self.embeddings.embed_query(query),limit=3)
            if not hits or hits[0].score<self.min_score: return {'found':False,'results':[],'error':None}
            return {'found':True,'results':[{'text':h.payload['text'],'source':h.payload['source'],'file':h.payload['file'],'score':h.score} for h in hits],'error':None}
        except Exception as exc: return {'found':False,'results':[],'error':f'Help center unavailable: {exc}'}

def rebuild(directory='data/help'):
    from qdrant_client.models import Distance, VectorParams, PointStruct
    name=os.getenv('QDRANT_COLLECTION','quickbasket_help'); client=get_vector_client(); chunks=load_chunks(directory)
    try: client.delete_collection(name)
    except Exception: pass
    dim=int(os.getenv('EMBEDDING_DIM','768')); client.create_collection(name, vectors_config=VectorParams(size=dim,distance=Distance.COSINE))
    vectors=get_embeddings().embed_documents([c.text for c in chunks])
    client.upsert(name,[PointStruct(id=i,vector=v,payload={'text':c.text,'page':c.page,'title':c.title,'section':c.section}) for i,(c,v) in enumerate(zip(chunks,vectors))])
    return len({c.page for c in chunks}),len(chunks)

def search_help(query, limit=3):
    client=get_vector_client(); name=os.getenv('QDRANT_COLLECTION','quickbasket_help'); score_cut=float(os.getenv('MIN_SCORE','0.6'))
    hits=client.search(name,query_vector=get_embeddings().embed_query(query),limit=limit)
    if not hits or hits[0].score<score_cut: return {'found':False,'results':[]}
    return {'found':True,'results':[{'text':h.payload['text'],'source':f"{h.payload['title']} › {h.payload['section']}",'score':h.score} for h in hits]}
