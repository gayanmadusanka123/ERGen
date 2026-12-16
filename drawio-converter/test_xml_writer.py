
from pathlib import Path

from app.diagram_parser import parse_drawio_xml
from app.xml_writer import write_ergen_xml


# 1. Read the Draw.io XML file.
drawio_path = Path("drawio.xml")
drawio_xml = drawio_path.read_text(encoding="utf-8")


# 2. Parse the Draw.io diagram into Python models.
parsed_diagram = parse_drawio_xml(drawio_xml)


# 3. Convert the parsed diagram into ERGen XML.
er_xml, warnings = write_ergen_xml(
    parsed_diagram=parsed_diagram,
    database_name="generated_db_new",
    username="postgres",
    password="1234",
    host="localhost",
    port="5433"
)


# 4. Display the generated XML.
print("\n========== GENERATED ERGEN XML ==========\n")
print(er_xml)


# 5. Display warnings.
print("\n========== WARNINGS ==========\n")

if warnings:
    for warning in warnings:
        print("-", warning)
else:
    print("No warnings.")


# 6. Save the generated XML for further testing.
output_path = Path("output_ergen.xml")
output_path.write_text(er_xml, encoding="utf-8")

print(f"\nXML saved to: {output_path.resolve()}")
