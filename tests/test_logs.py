import json
from copilot.logs import log_event,summarize_logs
from copilot.cli import format_log_line

def test_L1_L4_masked_json_line(tmp_path):
 p=tmp_path/'logs'/'copilot.jsonl'; log_event(p,'message_in',thread_id='abc',text='Call 0300-1234567')
 row=json.loads(p.read_text()); assert row['text']=='Call [PHONE]' and row['thread_id']=='abc' and len(p.read_text().splitlines())==1

def test_L4_nested_and_length(tmp_path):
 p=tmp_path/'log'; row=log_event(p,'message_out',args={'x':['a@b.com']},text='x'*600)
 assert row['args']['x']==['[EMAIL]'] and len(row['text'])==500

def test_L7_summary(tmp_path):
 p=tmp_path/'log'; assert set(summarize_logs(p))=={'messages_in','messages_out','tool_calls','tool_errors','blocked','refunds_approved','refunds_rejected','errors'}
 for event,fields in [('message_in',{}),('tool_call',{'ok':False}),('approval',{'tool':'issue_refund','decision':'reject'}),('guardrail_blocked',{})]: log_event(p,event,**fields)
 s=summarize_logs(p); assert s['messages_in']==1 and s['tool_errors']==1 and s['refunds_rejected']==1 and s['blocked']==1

def test_L8_readable_error_and_guardrail_details():
 error=format_log_line({'time':'now','level':'ERROR','thread_id':'x','event':'error','where':'chat','error':'Server disconnected'})
 blocked=format_log_line({'time':'now','level':'WARNING','thread_id':'x','event':'guardrail_blocked','rule':'jailbreak','text':'developer mode'})
 assert 'chat: Server disconnected' in error
 assert 'jailbreak: developer mode' in blocked
