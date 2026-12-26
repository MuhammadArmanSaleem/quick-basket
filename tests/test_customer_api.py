import json
import pytest
from fastapi.testclient import TestClient
from copilot.customer_agent import load_customers,check_login,build_customer_agent,chat_once,CUSTOMER_TOOL_NAMES
from copilot.store import Store
from tests.fakes import FakeChatModel

class Desk:
    def __init__(self): self.rows=[]
    def for_customer(self,cid): return [x for x in self.rows if x['customer_id']==cid]
    def create(self,cid,reason,summary,**kwargs):
        self.rows.append({'customer_id':cid,'ticket_id':'T-0001','status':'open','summary':summary,**kwargs})
        return {'ok':True,'ticket_id':'T-0001','status':'open','existing':False}
class Search:
    def search(self,query): return {'found':True,'results':[{'text':'Delivery policy','file':'test.md','source':'Delivery › Times','score':0.9}],'error':None}

def agent(tmp_path,script):
    model=FakeChatModel(script)
    return build_customer_agent(model,Store(today='2026-12-21'),Desk(),Search(),load_customers(),log_path=tmp_path/'log'),model

def client(tmp_path,script=None,max_messages=None):
    from copilot.api import create_app
    return TestClient(create_app(model=FakeChatModel(script or ['Hello']),store=Store(today='2026-12-21'),desk=Desk(),search=Search(),customers=load_customers(),log_path=tmp_path/'log',max_messages=max_messages))

def auth(c,cid='C-101',last4='4567'):
    r=c.post('/api/login',json={'customer_id':cid,'last4':last4});assert r.status_code==200
    return {'Authorization':'Bearer '+r.json()['token']}

def test_A1_login():
    cs=load_customers();assert len(cs)==25 and check_login(cs,'C-101','4567')
    assert not check_login(cs,'C-101','0000') and not check_login(cs,'C-999','4567')

def test_A4_exact_tools(tmp_path):
    a,m=agent(tmp_path,['hi']);chat_once(a,'C-101','x','hello')
    assert [t.name for t in m.bound_tools]==CUSTOMER_TOOL_NAMES

def test_A7_foreign_missing_same(tmp_path):
    a,m=agent(tmp_path,[{'name':'get_order','args':{'order_id':'QB-1002'}},'No order',{'name':'get_order','args':{'order_id':'QB-9999'}},'No order'])
    for q,ch in [('QB-1002','x'),('QB-9999','y')]: chat_once(a,'C-101',ch,q)
    assert 'No order found with ID QB-1002.' in m.calls[1][-1].content
    assert 'No order found with ID QB-9999.' in m.calls[3][-1].content

def test_A4_get_my_orders(tmp_path):
    a,m=agent(tmp_path,[{'name':'get_my_orders'},'Order listed']);chat_once(a,'C-101','x','my orders')
    data=json.loads(m.calls[1][-1].content);assert [x['order_id'] for x in data]==['QB-1001']
    assert set(data[0])=={'order_id','placed_on','status','total'}

def test_A9_sources(tmp_path):
    a,m=agent(tmp_path,[{'name':'search_help','args':{'query':'delivery'}},'From: Delivery']);r=chat_once(a,'C-101','x','delivery policy')
    assert r['sources']==['Delivery › Times']

def test_A6_customer_isolation(tmp_path):
    a,m=agent(tmp_path,['first','second']);chat_once(a,'C-101','same','my private context');chat_once(a,'C-102','same','hi')
    assert not any('my private context'==getattr(msg,'content',None) for msg in m.calls[-1])

def test_A8_health(tmp_path): assert client(tmp_path).get('/api/health').json()=={'status':'ok'}

def test_A1_login_error_same(tmp_path):
    c=client(tmp_path);a=c.post('/api/login',json={'customer_id':'C-101','last4':'0000'});b=c.post('/api/login',json={'customer_id':'none','last4':'0000'})
    assert a.status_code==b.status_code==401 and a.json()==b.json()

def test_A2_session_logout(tmp_path):
    c=client(tmp_path);h=auth(c);assert c.get('/api/tickets',headers=h).status_code==200
    assert c.post('/api/logout',headers=h).json()=={'ok':True};assert c.get('/api/tickets',headers=h).status_code==401

def test_A10_no_token(tmp_path):
    c=client(tmp_path);assert c.post('/api/chat',json={'chat_id':'x','message':'hi'}).status_code==401

def test_A9_api_chat(tmp_path):
    c=client(tmp_path);r=c.post('/api/chat',headers=auth(c),json={'chat_id':'x','message':'hello'});assert r.status_code==200 and r.json()=={'chat_id':'x','reply':'Hello','sources':[],'ticket':None}

def test_A5_ungrounded_policy(tmp_path):
    a,m=agent(tmp_path,['Delivery costs Rs 999.']);r=chat_once(a,'C-101','x','How much is delivery?')
    assert '999' not in r['reply'] and 'help center' in r['reply']

def test_A5_not_found_no_guess(tmp_path):
    class Missing:
        def search(self,q):return {'found':False,'results':[],'error':None}
    a=build_customer_agent(FakeChatModel([{'name':'search_help','args':{'query':'Lahore'}},'Yes, visit our shop in Lahore.']),Store(today='2026-12-21'),Desk(),Missing(),load_customers(),log_path=tmp_path/'log')
    r=chat_once(a,'C-101','x','Do you have a shop in Lahore?');assert 'visit our shop' not in r['reply'] and 'not find' in r['reply']

def test_A10_cors(tmp_path):
    c=client(tmp_path);r=c.options('/api/chat',headers={'Origin':'https://not-authorized.example','Access-Control-Request-Method':'POST'});assert 'access-control-allow-origin' not in r.headers

def test_A11_chat_failure(tmp_path):
    from copilot.api import create_app
    c=TestClient(create_app(model=FakeChatModel([]),store=Store(today='2026-12-21'),desk=Desk(),search=Search(),customers=load_customers(),log_path=tmp_path/'log'));r=c.post('/api/chat',headers=auth(c),json={'chat_id':'x','message':'hello'});assert r.status_code==200 and 'Sorry' in r.json()['reply'] and 'ticket' in r.json()['reply']

def test_A12_no_session_token_in_logs(tmp_path):
    c=client(tmp_path);h=auth(c);r=c.post('/api/chat',headers=h,json={'chat_id':'x','message':'hello'});assert r.status_code==200
    data=(tmp_path/'log').read_text();assert h['Authorization'][7:] not in data and 'C-101' in data
