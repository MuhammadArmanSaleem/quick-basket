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

if __name__=='__main__':
    try: print(get_model().invoke('Reply with one short greeting.').content)
    except RuntimeError as exc: raise SystemExit(str(exc)) from exc
