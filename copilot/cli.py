"""Terminal chat and audit log commands."""
import argparse
import json
from pathlib import Path
from uuid import uuid4
from langgraph.types import Command
from .agent import build_agent
from .config import get_model
from .store import Store
from .logs import log_event,summarize_logs
from .knowledge import rebuild

LOG='logs/copilot.jsonl'

def format_log_line(row):
    """Format one audit event with the fields staff need to diagnose it."""
    event=row.get('event','unknown')
    if event in ('message_in','message_out','guardrail_blocked'):
        detail=row.get('text','')
        if event=='guardrail_blocked': detail=f"{row.get('rule','unknown')}: {detail}"
    elif event=='tool_call':
        detail=f"{row.get('tool','unknown')} ok={row.get('ok')} ms={row.get('ms')} args={json.dumps(row.get('args',{}),ensure_ascii=False)}"
    elif event=='approval':
        detail=f"{row.get('tool','unknown')} {row.get('decision','unknown')}: {row.get('reason','')}"
    elif event=='error':
        detail=f"{row.get('where','unknown')}: {row.get('error','unknown error')}"
    elif event=='chat_flagged': detail=row.get('ticket_id','')
    else: detail=''
    return f"{row.get('time','')} [{row.get('level','INFO')}] {row.get('thread_id')} {event} {detail}".rstrip()

def chat():
    store=Store(); agent=build_agent(get_model(),store,log_path=LOG)
    thread=str(uuid4())
    print('QuickBasket staff chat. Type new for a new chat, exit to quit.')
    while True:
        try: message=input('Customer: ').strip()
        except (KeyboardInterrupt,EOFError): print(); break
        if message.casefold()=='exit': break
        if message.casefold()=='new': thread=str(uuid4()); print('Started a new chat.'); continue
        config={'configurable':{'thread_id':thread}}
        try:
            for chunk in agent.stream({'messages':[{'role':'user','content':message}]},config=config,stream_mode='updates'):
                for name,update in chunk.items():
                    if name=='model' and isinstance(update,dict):
                        for msg in update.get('messages',[]):
                            for call in getattr(msg,'tool_calls',[]): print('... using',call['name'])
            result=agent.get_state(config).values
            while agent.get_state(config).tasks and any(t.interrupts for t in agent.get_state(config).tasks):
                interrupts=[i for task in agent.get_state(config).tasks for i in task.interrupts]
                actions=interrupts[0].value.get('action_requests',[])
                decisions=[]
                for action in actions:
                    print('Refund approval requested:',json.dumps(action,ensure_ascii=False))
                    decision=input('Approve? [yes/no]: ').strip().casefold()
                    reason=input('Decision reason: ').strip()
                    approved=decision in ('yes','y')
                    decisions.append({'type':'approve'} if approved else {'type':'reject','message':reason or 'Staff rejected the request'})
                    log_event(LOG,'approval',thread_id=thread,tool='issue_refund',decision='approve' if approved else 'reject',reason=reason)
                result=agent.invoke(Command(resume={'decisions':decisions}),config=config)
            print('Copilot:',result['messages'][-1].text)
        except Exception as exc:
            log_event(LOG,'error',level='ERROR',thread_id=thread,where='chat',error=str(exc))
            print('Copilot: Sorry, something went wrong. I can create a support ticket for you.')

def show_logs(last=None):
    print(json.dumps(summarize_logs(LOG),indent=2))
    if last is not None:
        path=Path(LOG)
        if path.exists():
            for line in path.read_text(encoding='utf-8').splitlines()[-last:]:
                row=json.loads(line)
                print(format_log_line(row))

def main():
    parser=argparse.ArgumentParser(); sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('chat'); logs=sub.add_parser('logs'); logs.add_argument('--last',type=int)
    sub.add_parser('rebuildindex'); sub.add_parser('rebuild-index')
    args=parser.parse_args()
    if args.command=='chat': chat()
    elif args.command=='logs': show_logs(args.last)
    else:
        pages,chunks=rebuild(); print(f'Rebuilt {pages} pages and {chunks} chunks')

if __name__=='__main__': main()