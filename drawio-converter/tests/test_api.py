from pathlib import Path
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

DRAWIO_XML = Path("drawio.xml").read_text(encoding="utf-8")

def test_parse_endpoint():
    response = client.post(
        "/parse",
        json={"drawio_xml": DRAWIO_XML}
    )

    assert response.status_code == 200

    result = response.json()

    assert "entities" in result
    assert "relationships" in result

def test_convert_endpoint():
    payload = {
        "drawio_xml": DRAWIO_XML,
        "database_name": "generated_db_new",
        "username": "postgres",
        "password": "1234",
        "host": "localhost",
        "port": "5433"
    }

    response = client.post("/convert", json=payload)

    assert response.status_code == 200

    result = response.json()

    assert "er_xml" in result
    assert "warnings" in result
    assert "<database" in result["er_xml"]

def test_parse_endpoint_with_invalid_xml():
    response = client.post(
        "/parse",
        json={"drawio_xml": "<invalid"}
    )

    assert response.status_code == 400