"""Environment settings for the real chat model."""
import os
from datetime import date
from dotenv import load_dotenv

def store_today() -> str:
    load_dotenv()
    value=os.getenv('STORE_TODAY') or date.today().isoformat()
    date.fromisoformat(value)
    return value

def get_model():
    load_dotenv()
    if not os.getenv('GOOGLE_API_KEY'): raise RuntimeError('Set GOOGLE_API_KEY in .env before using the real model')
    name=os.getenv('MODEL')
    if not name: raise RuntimeError('Set MODEL in .env before using the real model')
    from langchain.chat_models import init_chat_model
    from langchain_core.rate_limiters import InMemoryRateLimiter
    rpm=int(os.getenv('REQUESTS_PER_MINUTE','6'))
    if rpm<1: raise ValueError('REQUESTS_PER_MINUTE must be positive')
    return init_chat_model(name,rate_limiter=InMemoryRateLimiter(requests_per_second=rpm/60,check_every_n_seconds=0.1,max_bucket_size=1),max_retries=3)

def get_embeddings():
    """Return the configured embedding provider; tests can monkeypatch this."""
    load_dotenv()
    model=os.getenv('EMBEDDING_MODEL','gemini-embedding-001')
    dim=int(os.getenv('EMBEDDING_DIM','768'))
    if model.startswith('fastembed:'):
        from fastembed import TextEmbedding
        from langchain_core.embeddings import Embeddings
        class FastEmbed(Embeddings):
            def __init__(self): self._model=TextEmbedding(model_name=model.split(':',1)[1])
            def embed_documents(self, texts): return [list(v) for v in self._model.embed(texts)]
            def embed_query(self, text): return list(next(self._model.embed([text])))
        return FastEmbed()
    if not os.getenv('GOOGLE_API_KEY'):
        raise RuntimeError('Set GOOGLE_API_KEY in .env before using Gemini embeddings')
    from langchain_google_genai import GoogleGenerativeAIEmbeddings
    return GoogleGenerativeAIEmbeddings(model=model, output_dimensionality=dim)

def get_vector_client():
    """Return Cloud Qdrant when configured, otherwise a persistent local client."""
    load_dotenv()
    from qdrant_client import QdrantClient
    url=os.getenv('QDRANT_URL','').strip()
    if url:
        return QdrantClient(url=url, api_key=os.getenv('QDRANT_API_KEY'))
    return QdrantClient(path=os.getenv('QDRANT_PATH','qdrant_data'))

if __name__=='__main__':
    import sys
    if len(sys.argv)>1 and sys.argv[1]=='rag':
        emb=get_embeddings(); print(len(emb.embed_query('QuickBasket delivery'))); get_vector_client().get_collections(); print('Qdrant OK')
    else:
      try: print(get_model().invoke('Reply with one short greeting.').text)
      except RuntimeError as exc: raise SystemExit(str(exc)) from exc