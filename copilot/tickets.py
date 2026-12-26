"""Persistent customer ticket desk and handover helpers."""
import sqlite3, re
from datetime import datetime, timezone

REASONS={'not_found':'normal','asked_for_human':'normal','refund_review':'high','safety':'urgent','legal':'high','chat_flagged':'high','tool_error':'normal'}
STATUSES=('open','in_progress','waiting_on_customer','resolved','closed')
MOVES={'open':{'in_progress','waiting_on_customer','resolved'},'in_progress':{'waiting_on_customer','resolved'},'waiting_on_customer':{'in_progress','resolved'},'resolved':{'closed','in_progress'},'closed':set()}
_rank={'low':0,'normal':1,'high':2,'urgent':3}

def detect_handover(text):
    t=' '.join(text.casefold().split())
    if re.search(r'\b(shock|smoke|fire|danger|unsafe|injur)',t): return 'safety'
    if re.search(r'\b(lawyer|legal|court|complaint|consumer protection)',t): return 'legal'
    if any(x in t for x in ('human','real person','talk to someone','talk to a person','customer care','manager','agent se baat','insaan se baat','kisi se baat','banday se baat')): return 'asked_for_human'
    return None

class TicketDesk:
    def __init__(self,db_path=':memory:'):
        self.db=sqlite3.connect(db_path,check_same_thread=False); self.db.row_factory=sqlite3.Row
        self.db.execute('''CREATE TABLE IF NOT EXISTS tickets(ticket_id INTEGER PRIMARY KEY AUTOINCREMENT, customer_id TEXT, order_id TEXT, category TEXT, priority TEXT, status TEXT, reason TEXT, summary TEXT, chat_summary TEXT, created_at TEXT, updated_at TEXT, staff_reply TEXT DEFAULT '', internal_note TEXT DEFAULT '', refund_sku TEXT, refund_amount REAL, refund_reason TEXT)'''); self.db.commit()
    def _row(self,row):
        if not row:return None
        d=dict(row); d['ticket_id']=f"T-{d['ticket_id']:04d}"; return d
    def create(self,customer_id,reason,summary,category='other',priority=None,order_id=None,chat_summary='',refund=None):
        priority=priority if priority and _rank.get(priority,1)>=_rank.get(REASONS.get(reason,'normal'),1) else REASONS.get(reason,'normal')
        q='SELECT * FROM tickets WHERE customer_id=? AND status NOT IN (\'resolved\',\'closed\') AND ((order_id=? AND order_id IS NOT NULL) OR (order_id IS NULL AND reason=?))'
        old=self.db.execute(q,(customer_id,order_id,reason)).fetchone()
        if old:
            self.add_note(self._row(old)['ticket_id'],summary); return {'ok':True,'ticket_id':self._row(old)['ticket_id'],'status':old['status'],'existing':True}
        now=datetime.now(timezone.utc).isoformat(); cur=self.db.execute('INSERT INTO tickets(customer_id,order_id,category,priority,status,reason,summary,chat_summary,created_at,updated_at,refund_sku,refund_amount,refund_reason) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',(customer_id,order_id,category,priority,'open',reason,summary[:200],chat_summary[:500],now,now,(refund or {}).get('sku'),(refund or {}).get('amount'),(refund or {}).get('refund_reason'))); self.db.commit(); return {'ok':True,'ticket_id':f'T-{cur.lastrowid:04d}','status':'open','existing':False}
    def get(self,ticket_id):
        try:n=int(ticket_id.split('-')[-1])
        except Exception:return None
        return self._row(self.db.execute('SELECT * FROM tickets WHERE ticket_id=?',(n,)).fetchone())
    def for_customer(self,customer_id):
        return [{k:d[k] for k in ('ticket_id','status','summary','order_id','staff_reply')} for d in map(self._row,self.db.execute('SELECT * FROM tickets WHERE customer_id=? ORDER BY created_at DESC',(customer_id,)).fetchall())]
    def open_tickets(self):
        rows=[self._row(x) for x in self.db.execute("SELECT * FROM tickets WHERE status NOT IN ('resolved','closed') ORDER BY created_at").fetchall()]; return sorted(rows,key=lambda x:(-_rank.get(x['priority'],1),x['created_at']))
    def set_status(self,ticket_id,status):
        d=self.get(ticket_id)
        if not d or status not in STATUSES or status not in MOVES[d['status']]: return {'ok':False,'error':'Invalid status transition'}
        self.db.execute('UPDATE tickets SET status=?,updated_at=? WHERE ticket_id=?',(status,datetime.now(timezone.utc).isoformat(),int(ticket_id.split('-')[-1]))); self.db.commit(); return {'ok':True}
    def reply(self,ticket_id,text):
        n=int(ticket_id.split('-')[-1]); self.db.execute("UPDATE tickets SET staff_reply=?,status='waiting_on_customer',updated_at=? WHERE ticket_id=?",(text,datetime.now(timezone.utc).isoformat(),n)); self.db.commit(); return {'ok':True}
    def add_note(self,ticket_id,text):
        n=int(ticket_id.split('-')[-1]); self.db.execute("UPDATE tickets SET internal_note=TRIM(internal_note || '\\n' || ?),updated_at=? WHERE ticket_id=?",(text,datetime.now(timezone.utc).isoformat(),n)); self.db.commit()

def reject_refund_ticket(desk,ticket_id,reason):
    desk.reply(ticket_id,reason); desk.set_status(ticket_id,'resolved'); return {'ok':True}

def approve_refund_ticket(desk,store,ticket_id):
    ticket=desk.get(ticket_id)
    if not ticket or not ticket.get('refund_sku'): return {'ok':False,'error':'Not a refund ticket'}
    result=store.issue_refund(ticket['order_id'],ticket['refund_sku'],ticket['refund_reason'],ticket['summary'])
    if not result.get('ok'): return {'ok':False,'error':result.get('error','Refund refused')}
    desk.set_status(ticket_id,'resolved'); return {'ok':True,'refund_id':result.get('refund_id'),'amount':result.get('amount')}
