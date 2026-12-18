import json
from copilot.config import store_today,get_model
from copilot.store import Store
from tests.fakes import FakeChatModel
from langchain.agents import create_agent
from langchain_core.tools import tool

def test_S7_data():
 s=Store(today='2026-12-21'); assert len(s.orders)==25 and len(s.products)==20

def test_S7_fake_inside_agent():
 @tool
 def echo(text:str)->str:
  """Repeat text."""
  return text
 fake=FakeChatModel([{'name':'echo','args':{'text':'yes'}},'done'])
 result=create_agent(fake,[echo]).invoke({'messages':[{'role':'user','content':'echo'}]})
 assert result['messages'][-1].content=='done' and fake.calls

def test_S7_settings(monkeypatch):
 monkeypatch.setenv('STORE_TODAY','2026-12-21'); assert store_today()=='2026-12-21'
 # An empty environment value prevents python-dotenv from reloading a private .env key.
 monkeypatch.setenv('GOOGLE_API_KEY','')
 try: get_model()
 except RuntimeError as exc: assert 'GOOGLE_API_KEY' in str(exc)
 else: raise AssertionError('Missing key was accepted')
