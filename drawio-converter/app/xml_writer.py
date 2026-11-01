import xml.etree.ElementTree as ET
from app.models import ParsedDiagram

def write_ergen_xml(
        parsed_diagram: ParsedDiagram,
        database_name: str,
        username: str,
        password: str,
        host: str,
        port: str
) -> str:

    root = ET.Element("database", {
        "name": database_name,
        "username": username,
        "password": password,
        "host": host,
        "port": port
    })

    for entity in parsed_diagram.entities:

        entity_element = ET.SubElement(
            root,
            "entity",
            {"name": entity.name}
        )

        for attribute in entity.attributes:
            ET.SubElement(
                entity_element,
                "attribute",
                {
                    "name": attribute.name,
                    "type": attribute.data_type,
                    "primaryKey": str(attribute.primary_key).lower(),
                    "required": str(attribute.required).lower()
                }
            )

    #Relationships
    ET.indent(root, space="    ")

    return ET.tostring(
        root,
        encoding="unicode",
        xml_declaration=True
    )

    