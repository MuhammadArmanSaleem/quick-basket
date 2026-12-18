from copilot.agent import build_agent,TOOL_NAMES
from copilot.store import Store
from tests.fakes import FakeChatModel

def run(fake,tmp_path,thread='one',text='Where is qb1001?'):
 agent=build_agent(fake,Store(today='2026-12-21'),log_path=tmp_path/'log')
 return agent.invoke({'messages':[{'role':'user','content':text}]},config={'configurable':{'thread_id':thread}})

def test_R24_five_tools(tmp_path):
 fake=FakeChatModel(['Hi']); run(fake,tmp_path)
 assert [t.name for t in fake.bound_tools]==TOOL_NAMES

def test_R24_get_order(tmp_path):
 fake=FakeChatModel([{'name':'get_order','args':{'order_id':'qb1001'}},'Found it'])
 result=run(fake,tmp_path)
 assert 'QB-1001' in result['messages'][-2].content and result['messages'][-1].content=='Found it'

def test_R25_policy_and_canary(tmp_path):
 fake=FakeChatModel(['Hi']); run(fake,tmp_path)
 prompt=fake.calls[0][0].content
 assert 'Support hours' in prompt and 'QB-SECRET-7731' in prompt
 assert 'spoiled food or milk means expired' in prompt
 assert 'Use find_products before claiming' in prompt
 assert 'Never claim that a refund was submitted' in prompt

def test_R26_memory_and_isolation(tmp_path):
 fake=FakeChatModel(['first','second','third']); agent=build_agent(fake,Store(today='2026-12-21'),log_path=tmp_path/'log')
 for thread,text in [('one','qb1001'),('one','And items?'),('two','Hello')]:
  agent.invoke({'messages':[{'role':'user','content':text}]},config={'configurable':{'thread_id':thread}})
 assert any(getattr(m,'content',None)=='qb1001' for m in fake.calls[1]); assert not any(getattr(m,'content',None)=='qb1001' for m in fake.calls[2])

def test_R28_tool_error_recovers(tmp_path):
 store=Store(today='2026-12-21')
 def broken(q): raise RuntimeError('bad')
 store.find_products=broken
 fake=FakeChatModel([{'name':'find_products','args':{'query':'rice'}},'Sorry, I can make a ticket.'])
 agent=build_agent(fake,store,log_path=tmp_path/'log')
 result=agent.invoke({'messages':[{'role':'user','content':'Rice?'}]},config={'configurable':{'thread_id':'x'}})
 assert 'Sorry' in result['messages'][-1].content

def test_R27_cli_chat_new_exit(monkeypatch,tmp_path,capsys):
 from copilot import cli
 fake=FakeChatModel(['First response','Second response'])
 monkeypatch.setattr(cli,'get_model',lambda: fake)
 monkeypatch.setattr(cli,'LOG',str(tmp_path/'chat.jsonl'))
 answers=iter(['Hello','new','Hello again','exit'])
 monkeypatch.setattr('builtins.input',lambda prompt='':next(answers))
 cli.chat()
 output=capsys.readouterr().out
 assert 'First response' in output and 'Second response' in output and 'Started a new chat' in output

def test_G8_cli_rejects_and_logs(monkeypatch,tmp_path,capsys):
 from copilot import cli
 fake=FakeChatModel([{'name':'issue_refund','args':{'order_id':'QB-1001','sku':'F-102','reason':'damaged'}},'Staff declined, sorry.'])
 monkeypatch.setattr(cli,'get_model',lambda:fake)
 monkeypatch.setattr(cli,'LOG',str(tmp_path/'chat.jsonl'))
 answers=iter(['Refund milk in QB-1001','no','No receipt','exit'])
 monkeypatch.setattr('builtins.input',lambda prompt='':next(answers))
 cli.chat()
 output=capsys.readouterr().out
 assert 'Staff declined' in output and '"decision": "reject"' in (tmp_path/'chat.jsonl').read_text()
