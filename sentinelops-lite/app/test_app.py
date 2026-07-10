import json
from app import application

def test_home():
    client = application.test_client()
    response = client.get("/")
    # వెబ్‌సైట్ సక్సెస్‌ఫుల్‌గా ఓపెన్ అవుతుందో లేదో చెక్ చేస్తుంది
    assert response.status_code == 200
    
    # ఇక్కడ JSON లోడ్ చేసే పాత లైన్ తీసేసి, వెబ్‌సైట్ లో నీ పేరు ఉందో లేదో వెరిఫై చేస్తున్నాం
    assert b"Lalitha Prasad" in response.data

def test_health():
    client = application.test_client()
    response = client.get("/health")
    assert response.status_code == 200