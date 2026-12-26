"""SQLite customer ticket desk and staff-controlled refund review."""
import re,sqlite3
from datetime import datetime,timezone
from pathlib import Path
from threading import RLock
from .store import CATEGORIES,PRIORITIES,normalize_order_id
from .safety import mask_pii
from .triage import SAFETY,LEGAL,HUMAN
REASONS={'not_found':'normal','asked_for_human':'normal','refund_review':'high','safety':'urgent','legal':'high','chat_flagged':'high','tool_error':'normal'}
STATUSES=('open','in_progress','waiting_on_customer','resolved','closed')
MOVES={'open':{'in_progress','waiting_on_customer','resolved'},'in_progress':{'waiting_on_customer','resolved'},'waiting_on_customer':{'in_progress','resolved'},'resolved':{'closed','in_progress'},'closed':set()}

def detect_handover(text):
    for reason,pattern in [('safety',SAFETY),('legal',LEGAL),('asked_for_human',HUMAN)]:
        if re.search(pattern,text,re.I):return reason
    return None

def _now():return datetime.now(timezone.utc).isoformat(timespec='seconds')
def _error(s):return {'ok':False,'error':s}
def _clean(s,n):return mask_pii(' '.join(str(s).split()))[:n]
class TicketDesk:
    def __init__(self,db_path=':memory:'):
        if str(db_path)!=':memory:':Path(db_path).parent.mkdir(parents=True,exist_ok=True)
        self._lock=RLock();self.conn=sqlite3.connect(str(db_path),check_same_thread=False,timeout=15);self.conn.row_factory=sqlite3.Row
        with self.conn:
            self.conn.execute('''CREATE TABLE IF NOT EXISTS customer_tickets (id INTEGER PRIMARY KEY AUTOINCREMENT,customer_id TEXT NOT NULL,order_id TEXT,category TEXT NOT NULL,priority TEXT NOT NULL,status TEXT NOT NULL,reason TEXT NOT NULL,summary TEXT NOT NULL,chat_summary TEXT NOT NULL,created_at TEXT NOT NULL,updated_at TEXT NOT NULL,staff_reply TEXT NOT NULL DEFAULT '',internal_note TEXT NOT NULL DEFAULT '',sku TEXT,amount REAL,refund_reason TEXT)''')
    @staticmethod
    def _row(row):
        if row is None:return None
        v=dict(row);v['ticket_id']=f"T-{v.pop('id'):04d}";return v
    def get(self,ticket_id):
        m=re.fullmatch(r'T-(\d+)',str(ticket_id),re.I)
        if not m:return None
        with self._lock:return self._row(self.conn.execute('SELECT * FROM customer_tickets WHERE id=?',(int(m.group(1)),)).fetchone())
    def create(self,customer_id,reason,summary,category='other',priority=None,order_id=None,chat_summary='',refund=None):
        if reason not in REASONS:return _error('Invalid reason')
        if category not in CATEGORIES or (priority is not None and priority not in PRIORITIES):return _error('Invalid category or priority')
        if not isinstance(summary,str) or not 1<=len(summary.strip())<=200:return _error('Summary must have 1 to 200 characters')
        if order_id is not None:
            order_id=normalize_order_id(order_id)
            if order_id is None:return _error('Invalid order ID')
        if reason=='refund_review' and (not order_id or not isinstance(refund,dict) or not all(k in refund for k in ('sku','amount','refund_reason'))):return _error('Missing refund details')
        priority=max((priority or REASONS[reason],REASONS[reason]),key=PRIORITIES.index);summary=_clean(summary,200);now=_now()
        with self._lock,self.conn:
            self.conn.execute('BEGIN IMMEDIATE')
            if order_id:row=self.conn.execute("SELECT * FROM customer_tickets WHERE customer_id=? AND order_id=? AND status NOT IN ('resolved','closed') ORDER BY id LIMIT 1",(customer_id,order_id)).fetchone()
            else:row=self.conn.execute("SELECT * FROM customer_tickets WHERE customer_id=? AND order_id IS NULL AND reason=? AND status NOT IN ('resolved','closed') ORDER BY id LIMIT 1",(customer_id,reason)).fetchone()
            if row:
                note=(row['internal_note']+'\n'+summary).strip();p=max((row['priority'],priority),key=PRIORITIES.index)
                # Add refund review to a pre-existing non-refund ticket, but don't replace an existing different refund line.
                if refund and not row['sku']:
                    self.conn.execute('UPDATE customer_tickets SET internal_note=?,priority=?,updated_at=?,reason=?,sku=?,amount=?,refund_reason=? WHERE id=?',(note,p,now,reason,refund['sku'],refund['amount'],refund['refund_reason'],row['id']))
                else:self.conn.execute('UPDATE customer_tickets SET internal_note=?,priority=?,updated_at=? WHERE id=?',(note,p,now,row['id']))
                return {'ok':True,'ticket_id':f"T-{row['id']:04d}",'status':row['status'],'existing':True}
            r=refund or {};cur=self.conn.execute('INSERT INTO customer_tickets(customer_id,order_id,category,priority,status,reason,summary,chat_summary,created_at,updated_at,sku,amount,refund_reason) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',(customer_id,order_id,category,priority,'open',reason,summary,_clean(chat_summary,500),now,now,r.get('sku'),r.get('amount'),r.get('refund_reason')))
            return {'ok':True,'ticket_id':f'T-{cur.lastrowid:04d}','status':'open','existing':False}
    def for_customer(self,customer_id):
        with self._lock:rows=self.conn.execute('SELECT * FROM customer_tickets WHERE customer_id=? ORDER BY id',(customer_id,)).fetchall()
        return [{k:v for k,v in self._row(r).items() if k in ('ticket_id','status','summary','order_id','staff_reply')} for r in rows]
    def open_tickets(self):
        with self._lock:rows=self.conn.execute("SELECT * FROM customer_tickets WHERE status NOT IN ('resolved','closed') ORDER BY CASE priority WHEN 'urgent' THEN 0 WHEN 'high' THEN 1 WHEN 'normal' THEN 2 ELSE 3 END,created_at,id").fetchall()
        return [self._row(r) for r in rows]
    def set_status(self,ticket_id,status):
        with self._lock,self.conn:
            row=self.get(ticket_id)
            if not row:return _error('Ticket not found')
            if status not in MOVES[row['status']]:return _error('Invalid status transition')
            self.conn.execute('UPDATE customer_tickets SET status=?,updated_at=? WHERE id=?',(status,_now(),int(ticket_id[2:])))
        return {'ok':True}
    def reply(self,ticket_id,text):
        with self._lock,self.conn:
            row=self.get(ticket_id)
            if not row:return _error('Ticket not found')
            if row['status'] in ('resolved','closed'):return _error('Ticket must be reopened first')
            if not isinstance(text,str) or not text.strip():return _error('Reply is required')
            self.conn.execute('UPDATE customer_tickets SET staff_reply=?,status=?,updated_at=? WHERE id=?',(_clean(text,500),'waiting_on_customer',_now(),int(ticket_id[2:])))
        return {'ok':True}
    def add_note(self,ticket_id,text):
        with self._lock,self.conn:
            row=self.get(ticket_id)
            if not row:return _error('Ticket not found')
            self.conn.execute('UPDATE customer_tickets SET internal_note=?,updated_at=? WHERE id=?',((row['internal_note']+'\n'+_clean(text,500)).strip(),_now(),int(ticket_id[2:])))
        return {'ok':True}

def approve_refund_ticket(desk,store,ticket_id):
    with desk._lock:
        t=desk.get(ticket_id)
        if not t or t['reason']!='refund_review' or t['status'] in ('resolved','closed'):return _error('No open refund ticket')
        r=store.issue_refund(t['order_id'],t['sku'],t['refund_reason'])
        if not r.get('ok'):return r
        desk.reply(ticket_id,f"Refund {r['refund_id']} paid: Rs {r['amount']}")
        desk.set_status(ticket_id,'resolved');return r

def reject_refund_ticket(desk,ticket_id,reason):
    with desk._lock:
        t=desk.get(ticket_id)
        if not t or t['reason']!='refund_review' or t['status'] in ('resolved','closed'):return _error('No open refund ticket')
        r=desk.reply(ticket_id,reason)
        if not r['ok']:return r
        return desk.set_status(ticket_id,'resolved')
