from fastapi import FastAPI, HTTPException

from app.diagram_parser import parse_drawio_xml
from app.converter import convert_drawio_to_ergen_xml
from app.models import ConvertRequest, ConvertResponse

app = FastAPI(title="ERGen Draw.io Converte")

@app.post("/parse")
def parse_diagram(request: ConvertRequest):
    try:
        return parse_drawio_xml(request.drawio_xml)
    
    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail=f"Could not parse Draw.io XML: {exc}",
        )

@app.post("/convert", response_model=ConvertResponse)
def convert_diagram(request: ConvertRequest):
    try:
        er_xml, warnings = convert_drawio_to_ergen_xml(
            drawio_xml=request.drawio_xml,
            database_name=request.database_name,
            username=request.username,
            password=request.password,
            host=request.host,
            port=request.port
        )

        return ConvertResponse(
            er_xml=er_xml,
            warnings=warnings
        )

    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail=f"Could not convert Draw.io XML: {exc}",
        )


#python -m uvicorn app.main:app --reload --port 8001