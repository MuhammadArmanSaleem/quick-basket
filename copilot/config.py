"""Environment settings for the real chat model and Pinecone vector store."""
import os
from datetime import date
from dotenv import load_dotenv

def store_today():
    load_dotenv(); value=os.getenv("STORE_TODAY") or date.today().isoformat(); date.fromisoformat(value); return value

def get_model():
    load_dotenv()
    if not os.getenv("GOOGLE_API_KEY"): raise RuntimeError("Set GOOGLE_API_KEY in .env before using the real model")
    from langchain.chat_models import init_chat_model
    from langchain_core.rate_limiters import InMemoryRateLimiter
    rpm=int(os.getenv("REQUESTS_PER_MINUTE","6"))
    return init_chat_model(os.getenv("MODEL"),rate_limiter=InMemoryRateLimiter(requests_per_second=rpm/60,check_every_n_seconds=.1,max_bucket_size=1),max_retries=3)

def get_embeddings():
    load_dotenv(); model=os.getenv("EMBEDDING_MODEL","gemini-embedding-001"); dim=int(os.getenv("EMBEDDING_DIM","768"))
    if model.startswith("fastembed:"):
        raise RuntimeError("FastEmbed backup is not enabled in this Pinecone deployment")
    if not os.getenv("GOOGLE_API_KEY"): raise RuntimeError("Set GOOGLE_API_KEY in .env before using Gemini embeddings")
    from langchain_google_genai import GoogleGenerativeAIEmbeddings
    return GoogleGenerativeAIEmbeddings(model=model,output_dimensionality=dim)

def get_vector_client():
    load_dotenv()
    from pinecone import Pinecone
    key=os.getenv("PINECONE_API_KEY")
    if not key: raise RuntimeError("Set PINECONE_API_KEY in .env before using Pinecone")
    return Pinecone(api_key=key)

if __name__=="__main__":
    import sys
    if len(sys.argv)>1 and sys.argv[1]=="rag":
        print(len(get_embeddings().embed_query("QuickBasket delivery"))); get_vector_client().list_indexes(); print("Pinecone OK")
    else: print(get_model().invoke("Reply with one short greeting.").text)