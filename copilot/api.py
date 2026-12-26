"""Customer-facing FastAPI API; no provider keys are sent to browsers."""
import os,secrets,time
from collections import defaultdict,deque
from threading import RLock
from fastapi import FastAPI,Header,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel,Field
from .customer_agent import load_customers,check_login,build_customer_agent,chat_once
from .logs import log_event

class Login(BaseModel):
    customer_id:str
    last4:str
class Chat(BaseModel):
    chat_id:str=Field(min_length=1,max_length=100)
    message:str

def create_app(model=None,store=None,desk=None,search=None,customers=None,log_path='logs/copilot.jsonl',frontend_origin=None,max_messages=None):
    from dotenv import load_dotenv
    if any(x is None for x in (model,store,desk,search,customers)):load_dotenv()
    from .config import get_model,get_embeddings,get_vector_client
    from .store import Store
    from .knowledge import HelpSearch
    if customers is None:customers=load_customers()
    if model is None:model=get_model()
    if store is None:store=Store(db_path=os.getenv('DB_PATH','db/quickbasket.db'))
    if desk is None:
        from .tickets import TicketDesk
        desk=TicketDesk(os.getenv('DB_PATH','db/quickbasket.db'))
    if search is None:search=HelpSearch(get_vector_client(),get_embeddings(),os.getenv('PINECONE_INDEX_NAME','quickbasket-help'),float(os.getenv('MIN_SCORE','0.6')))
    app=FastAPI(title='QuickBasket Customer Assistant')
    origin=frontend_origin or os.getenv('FRONTEND_ORIGIN','http://localhost:3000')
    app.add_middleware(CORSMiddleware,allow_origins=[origin],allow_methods=['GET','POST'],allow_headers=['Authorization','Content-Type'])
    agent=build_customer_agent(model,store,desk,search,customers,log_path=log_path)
    sessions={}; chat_locks=defaultdict(RLock); failures=defaultdict(deque); locked={}; messages=defaultdict(deque); lock=RLock(); cap=max_messages if max_messages is not None else int(os.getenv('MAX_MESSAGES_PER_10_MIN','20'))
    def who(header):
        token=header[7:] if header and header.startswith('Bearer ') else None
        with lock:cid=sessions.get(token)
        if not cid:raise HTTPException(401,'Invalid or expired session.')
        return cid
    def limit(queue,now):
        while queue and queue[0]<=now-600:queue.popleft()
    @app.get('/api/health')
    def health():return {'status':'ok'}
    @app.post('/api/login')
    def login(req:Login):
        cid=req.customer_id.strip().upper();now=time.monotonic()
        with lock:
            if locked.get(cid,0)>now:raise HTTPException(429,'Too many login attempts. Please try again later.')
            q=failures[cid];limit(q,now)
            ok=check_login(customers,cid,req.last4)
            log_event(log_path,'login',level='INFO' if ok else 'WARNING',customer_id=cid,ok=ok)
            if not ok:
                q.append(now)
                if len(q)>=5:locked[cid]=now+600;q.clear()
                raise HTTPException(401,'Wrong customer ID or digits.')
            q.clear();token=secrets.token_urlsafe(32);sessions[token]=cid
        return {'token':token,'customer_id':cid,'name':customers[cid]['name']}
    @app.post('/api/logout')
    def logout(authorization:str|None=Header(default=None)):
        who(authorization)
        with lock:sessions.pop(authorization[7:],None)
        return {'ok':True}
    @app.get('/api/tickets')
    def tickets(authorization:str|None=Header(default=None)):
        return {'tickets':desk.for_customer(who(authorization))}
    @app.post('/api/chat')
    def chat(req:Chat,authorization:str|None=Header(default=None)):
        cid=who(authorization);now=time.monotonic()
        with lock:
            q=messages[cid];limit(q,now)
            if len(q)>=cap:
                log_event(log_path,'rate_limited',level='WARNING',customer_id=cid)
                raise HTTPException(429,'Too many messages. Please try again in a few minutes.')
            q.append(now)
        from .tickets import detect_handover
        from .safety import check_input, mask_pii
        from .triage import triage_message
        reason=detect_handover(req.message) if not check_input(req.message) else None
        escalated=None
        if reason:
            summary=mask_pii(req.message)[:200] or 'Customer requested help';kw={}
            try:
                triage=triage_message(req.message,model)
                kw={'category':triage.category,'priority':triage.priority,'chat_summary':triage.summary}
                if triage.order_id in customers[cid]['order_ids']:kw['order_id']=triage.order_id
            except Exception:pass
            ticket=desk.create(cid,reason,summary,**kw)
            if ticket.get('ok'):
                escalated={'ticket_id':ticket['ticket_id'],'status':ticket['status']}
                log_event(log_path,'escalated',customer_id=cid,thread_id=f'{cid}:{req.chat_id}',reason=reason,ticket_id=ticket['ticket_id'])
        try:
            with chat_locks[(cid,req.chat_id)]:r=chat_once(agent,cid,req.chat_id,req.message)
        except Exception:
            log_event(log_path,'error',level='ERROR',customer_id=cid,thread_id=f'{cid}:{req.chat_id}',where='chat',error='Customer chat failed')
            r={'reply':'Sorry, something went wrong. Our team can help through a support ticket.','sources':[],'ticket':None}
        if escalated and not r.get('ticket'):
            r['ticket']=escalated;r['reply']+=f"\nTicket {escalated['ticket_id']} ({escalated['status']}). Our team replies within 24 hours."
        return {'chat_id':req.chat_id,**r}
    from pathlib import Path
    from fastapi.staticfiles import StaticFiles
    from fastapi.responses import FileResponse
    web=Path(__file__).resolve().parent.parent/'web'
    if web.is_dir():
        app.mount('/assets',StaticFiles(directory=web),name='assets')
        @app.get('/',include_in_schema=False)
        def home():return FileResponse(web/'index.html')
    return app
