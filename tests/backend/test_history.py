import json
from datetime import datetime, timedelta
from backend.models import FortuneRecord

def test_get_history_empty(client):
    # Act
    response = client.get("/api/history")
    
    # Assert
    assert response.status_code == 200
    assert response.json() == []

def test_get_history_with_records(client, db_session):
    # Arrange: Insert some mock records with different timestamps
    now = datetime.utcnow()
    
    record1 = FortuneRecord(
        result="大吉", 
        poem="Test poem 1", 
        details=json.dumps({"願望": "實現"}),
        created_at=now - timedelta(minutes=10)
    )
    record2 = FortuneRecord(
        result="凶", 
        poem="Test poem 2", 
        details=json.dumps({"願望": "難以實現"}),
        created_at=now
    )
    
    db_session.add(record1)
    db_session.add(record2)
    db_session.commit()
    
    # Act
    response = client.get("/api/history")
    
    # Assert
    assert response.status_code == 200
    data = response.json()
    
    # Should have 2 records
    assert len(data) == 2
    
    # Should be ordered by created_at DESC (newest first)
    assert data[0]["result"] == "凶"
    assert data[1]["result"] == "大吉"
