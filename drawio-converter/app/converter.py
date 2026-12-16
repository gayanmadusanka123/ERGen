from app.diagram_parser import parse_drawio_xml
from app.xml_writer import write_ergen_xml


def convert_drawio_to_ergen_xml(
    drawio_xml: str,
    database_name: str,
    username: str,
    password: str,
    host: str,
    port: str
):
    parsed_diagram = parse_drawio_xml(drawio_xml)

    print("\n--- ENTITY NAMES ---")
    for entity in parsed_diagram.entities:
        print(repr(entity.name))

    print("\n--- RELATIONSHIP ENTITY NAMES ---")
    for relationship in parsed_diagram.relationships:
        print(relationship.entities)

    er_xml, warnings = write_ergen_xml(
        parsed_diagram=parsed_diagram,
        database_name=database_name,
        username=username,
        password=password,
        host=host,
        port=port
    )

    return er_xml, warnings