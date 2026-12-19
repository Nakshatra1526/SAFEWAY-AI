from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health():
    assert client.get("/api/health").status_code==200
def test_pilot_segments_are_real_source_rows():
    r=client.get("/api/pilot/segments"); assert r.status_code==200
    rows=r.json(); assert len(rows)==3
    assert rows[0]["pavement_condition_2014_15"]=="Poor"
def test_ml_readiness_does_not_claim_accuracy():
    r=client.get("/api/pilot/model-readiness"); assert r.status_code==200
    assert r.json()["status"]=="NOT_EVALUABLE_YET"
    assert r.json()["metrics"] is None
