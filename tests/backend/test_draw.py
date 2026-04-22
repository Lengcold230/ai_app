from backend.models import FortuneRecord

def test_draw_fortune_success(client, db_session):
    # Act: Call the draw API
    response = client.post("/api/draw")
    
    # Assert: Check response status and JSON structure
    assert response.status_code == 200
    data = response.json()
    
    assert "id" in data
    assert "result" in data
    assert "poem" in data
    assert "details" in data
    assert "created_at" in data
    
    # Assert: Verify the data was actually saved in the database
    db_record = db_session.query(FortuneRecord).filter(FortuneRecord.id == data["id"]).first()
    assert db_record is not None
    assert db_record.result == data["result"]
    assert db_record.poem == data["poem"]
