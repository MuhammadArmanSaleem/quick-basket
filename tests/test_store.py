import pytest
from copilot.store import Store, normalize_order_id
from copilot.safety import mask_pii

@pytest.fixture
def store(): return Store(today='2026-12-21')

@pytest.mark.parametrize('raw', ['qb1001','QB 1001','#qb-1001',' QB-1001 '])
def test_R1_normalizes(raw): assert normalize_order_id(raw)=='QB-1001'
@pytest.mark.parametrize('raw', ['QB-123','xQB-1001','QB-10011','QB_1001'])
def test_R1_rejects_invalid(raw): assert normalize_order_id(raw) is None
def test_R2_order_fields(store):
 o=store.get_order('qb1001'); assert o['total']==3020 and o['items'][0]['line_total']==520 and o['status']=='delivered'
def test_R2_unknown(store): assert store.get_order('QB-9999') is None
def test_R3_phone(store): assert store.get_order('qb1001')['phone']=='0300-*****67'
def test_R4_note(store): assert '[PHONE]' in store.get_order('QB-1018')['note']
def test_R5_all_pii():
 assert mask_pii('0300-1234567 12345-1234567-1 a@b.com 1234 5678 9012 3456')=='[PHONE] [CNIC] [EMAIL] [CARD]'
def test_R5_preserves_order(): assert mask_pii('QB-1001 Rs 3020')=='QB-1001 Rs 3020'
def test_R6_search(store): assert store.find_products('milk')[0]['sku']=='F-102'
def test_R6_empty(store): assert store.find_products('  ')==[]
def test_R7_status(store): assert not store.check_refund('QB-1005','F-102','damaged')['eligible']
def test_R8_sku(store): assert not store.check_refund('QB-1001','BAD','damaged')['eligible']
def test_R9_reason(store): assert store.check_refund('QB-1001','f-102','Wrong item')['eligible']
def test_R9_bad_reason(store): assert not store.check_refund('QB-1001','F-102','anything')['eligible']
def test_R10_category(store): assert not store.check_refund('QB-1001','F-102','changed_mind')['eligible']
def test_R11_day7(store): assert store.check_refund('QB-1003','E-401','damaged')['amount']==6500
def test_R11_day8(store): assert not store.check_refund('QB-1004','H-301','damaged')['eligible']
def test_R11_fresh_day2(store): assert not store.check_refund('QB-1002','F-104','damaged')['eligible']
def test_R12_line_only(store): assert store.check_refund('QB-1001','F-102','damaged')['amount']==520
def test_R13_once(store):
 assert store.issue_refund('QB-1001','F-102','damaged')['ok']; assert not store.issue_refund('QB-1001','F-102','missing')['ok']
def test_R14_number_only_success(store):
 assert not store.issue_refund('QB-1004','H-301','damaged')['ok']; assert store.issue_refund('QB-1001','F-102','damaged')['refund_id']=='RF-0001'
def test_R15_ticket_validation(store): assert not store.create_ticket('','other','high')['ok']
def test_R16_ticket_enum(store): assert not store.create_ticket('Help','invalid','normal')['ok']
def test_R17_ticket_id(store): assert store.create_ticket('Help','other','normal')['ticket_id']=='T-0001'
def test_R18_isolation(store):
 store.create_ticket('Help','other','normal'); assert Store(today='2026-12-21').list_tickets()==[]
