from tests.test_customer_api import client

def test_W1_W2_W6_W7_customer_document(tmp_path):
    r=client(tmp_path).get('/')
    assert r.status_code==200
    for phrase in ('Customer ID','Last 4 phone digits','Send','Talk to a person','My tickets','New chat','Log out'):
        assert phrase in r.text

def test_W8_static_same_origin(tmp_path):
    c=client(tmp_path);js=c.get('/assets/app.js');css=c.get('/assets/style.css')
    assert js.status_code==css.status_code==200
    assert '/api/login' in js.text and '/api/chat' in js.text and '/api/tickets' in js.text and '/api/logout' in js.text
    assert 'GOOGLE_API_KEY' not in js.text and 'QDRANT_API_KEY' not in js.text and 'innerHTML' not in js.text
    assert '@media' in css.text
