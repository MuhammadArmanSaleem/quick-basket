"""Privacy-safe JSON Lines audit events."""
from datetime import datetime
from pathlib import Path
import json
import os
from .safety import mask_pii

_KEYS=('messages_in','messages_out','tool_calls','tool_errors','blocked','refunds_approved','refunds_rejected','errors')

def _safe(value):
    if isinstance(value,str):
        value=mask_pii(value)
        for key in ('GOOGLE_API_KEY','QDRANT_API_KEY'):
            secret=os.getenv(key,'')
            if secret:value=value.replace(secret,'[REDACTED]')
        return value
    if isinstance(value,dict): return {k:_safe(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)): return [_safe(v) for v in value]
    return value

def log_event(path,event,level='INFO',**fields):
    """Append one masked event with a timestamp and chat identity."""
    record={'time':datetime.now().isoformat(timespec='seconds'),'level':level,'event':event,
            'thread_id':fields.pop('thread_id',None)}
    record.update(_safe(fields))
    if 'text' in record and isinstance(record['text'],str):
        record['text']=record['text'][:200 if event=='guardrail_blocked' else 500]
    target=Path(path); target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('a',encoding='utf-8') as out: out.write(json.dumps(record,ensure_ascii=False)+'\n')
    return record

def summarize_logs(path):
    """Count auditable support events in a log, tolerating an absent file."""
    totals=dict.fromkeys(_KEYS,0)
    target=Path(path)
    if not target.exists(): return totals
    for line in target.read_text(encoding='utf-8').splitlines():
        try: item=json.loads(line)
        except ValueError: continue
        event=item.get('event')
        if event=='message_in': totals['messages_in']+=1
        if event=='message_out': totals['messages_out']+=1
        if event=='tool_call':
            totals['tool_calls']+=1
            if item.get('ok') is False: totals['tool_errors']+=1
        if event in ('guardrail_blocked','prompt_leak_blocked'): totals['blocked']+=1
        if event=='approval' and item.get('tool')=='issue_refund':
            if item.get('decision') in ('approve','auto'): totals['refunds_approved']+=1
            if item.get('decision')=='reject': totals['refunds_rejected']+=1
        if item.get('level')=='ERROR': totals['errors']+=1
    return totals
