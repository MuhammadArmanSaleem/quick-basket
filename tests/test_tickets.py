from copilot.tickets import TicketDesk,detect_handover,approve_refund_ticket,reject_refund_ticket
from copilot.store import Store

def make(desk,reason='not_found',order=None,refund=None):return desk.create('C-101',reason,'Need help',order_id=order,refund=refund)
def test_T1_restart(tmp_path):
 p=tmp_path/'desk.db';a=TicketDesk(p);r=make(a);b=TicketDesk(p);assert b.get(r['ticket_id'])['summary']=='Need help'
def test_T2_fields():
 d=TicketDesk();r=make(d);t=d.get(r['ticket_id']);assert t['ticket_id']=='T-0001' and t['status']=='open' and t['customer_id']=='C-101'
def test_T2_invalid_summary():assert not TicketDesk().create('C-101','not_found','')['ok']
def test_T3_moves():
 d=TicketDesk();k=make(d)['ticket_id'];assert not d.set_status(k,'closed')['ok'];assert d.set_status(k,'in_progress')['ok'];assert d.set_status(k,'resolved')['ok'];assert d.set_status(k,'closed')['ok'];assert not d.set_status(k,'in_progress')['ok']
def test_T4_priority():
 d=TicketDesk();r=d.create('C-101','safety','Fire',priority='low');assert d.get(r['ticket_id'])['priority']=='urgent'
def test_T5_human_words():assert detect_handover('Talk   to a person please')=='asked_for_human'
def test_R21_R22_priority():assert detect_handover('I need a lawyer and saw smoke')=='safety' and detect_handover('court')=='legal' and detect_handover('fireplace') is None
def test_T7_same_order_dedup():
 d=TicketDesk();a=make(d,order='QB-1001');b=make(d,'legal',order='QB-1001');assert b['existing'] and a['ticket_id']==b['ticket_id'];assert d.get(a['ticket_id'])['priority']=='high'
def test_T7_closed_new():
 d=TicketDesk();a=make(d);d.set_status(a['ticket_id'],'resolved');assert make(d)['ticket_id']!=a['ticket_id']
def test_T10_customer_public_fields():
 d=TicketDesk();make(d);d.create('C-102','legal','No');rows=d.for_customer('C-101');assert len(rows)==1 and set(rows[0])=={'ticket_id','status','summary','order_id','staff_reply'}
def test_T11_sort_and_reply():
 d=TicketDesk();a=make(d);b=d.create('C-102','safety','Smoke');assert d.open_tickets()[0]['ticket_id']==b['ticket_id'];assert d.reply(a['ticket_id'],'Update')['ok'];assert d.get(a['ticket_id'])['status']=='waiting_on_customer'
def test_T8_approve_checks_again(tmp_path):
 p=tmp_path/'db';d=TicketDesk(p);s=Store(today='2026-12-21',db_path=p);r=make(d,'refund_review','QB-1001',{'sku':'G-201','amount':2350,'refund_reason':'damaged'});a=approve_refund_ticket(d,s,r['ticket_id']);assert a['ok'] and a['amount']==2350;assert not approve_refund_ticket(d,s,r['ticket_id'])['ok'];assert d.get(r['ticket_id'])['status']=='resolved'
def test_R13_refunds_persist(tmp_path):
 p=tmp_path/'db';s=Store(today='2026-12-21',db_path=p);assert s.issue_refund('QB-1001','F-102','damaged')['ok'];s2=Store(today='2026-12-21',db_path=p);assert not s2.issue_refund('QB-1001','F-102','damaged')['ok']
def test_T11_reject_refund():
 d=TicketDesk();r=make(d,'refund_review','QB-1001',{'sku':'G-201','amount':2350,'refund_reason':'damaged'});assert reject_refund_ticket(d,r['ticket_id'],'Denied')['ok'];assert d.get(r['ticket_id'])['status']=='resolved'
