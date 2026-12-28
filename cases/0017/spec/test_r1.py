from app import health

def test_r1_health_returns_ok_json():
    assert health() == {"status": "ok"}
    assert set(health().keys()) == {"status"}
