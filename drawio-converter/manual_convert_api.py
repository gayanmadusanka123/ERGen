from pathlib import Path
import requests

drawio_xml = Path("drawio.xml").read_text(encoding="utf-8")

payload = {
    "drawio_xml": drawio_xml,
    "database_name": "generated_db_new",
    "username": "postgres",
    "password": "1234",
    "host": "localhost",
    "port": "5433"
}

response = requests.post(
    "http://127.0.0.1:8001/convert",
    json=payload
)

print("Status:", response.status_code)
print(response.text)

if response.status_code == 200:
    result = response.json()

    Path("api_generated_ergen.xml").write_text(
        result["er_xml"],
        encoding="utf-8"
    )

    print("Generated XML saved successfully.")