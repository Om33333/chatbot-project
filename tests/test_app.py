from app.app import app

def test_health():
    client = app.test_client()
    r = client.get('/health')
    assert r.status_code == 200
    assert r.get_json()['status'] == 'ok'

def test_chat_empty():
    client = app.test_client()
    r = client.post('/chat', json={})
    assert r.status_code == 400

def test_chat_response():
    client = app.test_client()
    r = client.post('/chat', json={'message':'Hello'})
    assert r.status_code == 200
    data = r.get_json()
    assert 'reply' in data
