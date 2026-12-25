"""Load, index and retrieve the fictional QuickBasket help centre."""
from pathlib import Path
from langchain_core.documents import Document
from qdrant_client.models import Distance, VectorParams, PointStruct


def load_help_pages(folder='data/help'):
    pages=[]
    for path in sorted(Path(folder).glob('*.md')):
        text=path.read_text(encoding='utf-8')
        title=next((line[2:].strip() for line in text.splitlines() if line.startswith('# ')), path.stem)
        pages.append(Document(page_content=text,metadata={'file':path.name,'title':title}))
    return pages


def split_pages(pages,max_chars=800):
    if max_chars<1: raise ValueError('max_chars must be positive')
    overlap=min(80,max_chars//8)
    result=[]
    for page in pages:
        heading=page.metadata['title']; body=[]
        def flush():
            text='\n'.join(body).strip(); body.clear()
            while text:
                cut=min(len(text),max_chars)
                if cut<len(text):
                    boundary=text.rfind(' ',0,cut)
                    if boundary>=max_chars//2 and boundary>0: cut=boundary
                part=text[:cut].strip()
                if part:
                    result.append(Document(page_content=part,metadata={**page.metadata,'heading':heading,'source':f"{page.metadata['title']} › {heading}"}))
                if cut==len(text): break
                text=text[max(1,cut-overlap):].lstrip()
        for line in page.page_content.splitlines():
            if line.startswith('## '): flush(); heading=line[3:].strip()
            elif not line.startswith('# '): body.append(line)
        flush()
    return result


def build_index(client,embeddings,collection='quickbasket_help',folder='data/help'):
    pages=load_help_pages(folder);chunks=split_pages(pages)
    vectors=embeddings.embed_documents([chunk.page_content for chunk in chunks])
    if not vectors: raise ValueError('No help pages or chunks to index')
    if len(vectors)!=len(chunks): raise ValueError('Unexpected embedding count')
    if client.collection_exists(collection): client.delete_collection(collection)
    client.create_collection(collection,vectors_config=VectorParams(size=len(vectors[0]),distance=Distance.COSINE))
    client.upsert(collection,points=[PointStruct(id=i,vector=list(vector),payload={'text':doc.page_content,**doc.metadata}) for i,(doc,vector) in enumerate(zip(chunks,vectors))])
    return {'pages':len(pages),'chunks':len(chunks)}


class HelpSearch:
    def __init__(self,client,embeddings,collection='quickbasket_help',min_score=0.6):
        self.client=client;self.embeddings=embeddings;self.collection=collection;self.min_score=min_score

    def search(self,query):
        try:
            hits=self.client.query_points(self.collection,query=self.embeddings.embed_query(query),limit=3).points
            if not hits or hits[0].score<self.min_score:
                return {'found':False,'results':[],'error':None}
            return {'found':True,'results':[{'text':h.payload['text'],'source':h.payload['source'],'file':h.payload['file'],'score':h.score} for h in hits],'error':None}
        except Exception:
            return {'found':False,'results':[],'error':'Help center unavailable. Please try again or contact our team.'}


def rebuild(directory='data/help'):
    """CLI compatibility shim, retaining the required shared index format."""
    import os
    from .config import get_embeddings,get_vector_client
    from contextlib import closing
    with closing(get_vector_client()) as client:
        r=build_index(client,get_embeddings(),os.getenv('QDRANT_COLLECTION','quickbasket_help'),directory)
    return r['pages'],r['chunks']
