import re
import xml.etree.ElementTree as ET

from app.models import ParsedDiagram

def to_pascal_case(name: str) -> str:
    """
    Convert a Draw.io entity name into a Java class name.

    Examples:
    Registration & Enrollment -> RegistrationEnrollment
    studyProgramme -> StudyProgramme
    Student Details -> StudentDetails
    """
    words = re.findall(r"[A-Za-z0-9]+", name)

    if not words:
        return "GeneratedEntity"

    result = "".join(
        word[0].upper() + word[1:]
        for word in words
    )

    # Java identifiers cannot start with a number.
    if result[0].isdigit():
        result = "Entity" + result

    return result


def to_camel_case(name: str) -> str:
    """
    Convert a name into a Java variable/field name.

    Examples:
    RegistrationEnrollment -> registrationEnrollment
    Student Details -> studentDetails
    """
    pascal_name = to_pascal_case(name)

    return pascal_name[0].lower() + pascal_name[1:]

def pluralize(word: str) -> str:
    """
    Convert a singular word into a basic plural form.
    """
    if word.endswith(("s", "x", "z", "ch", "sh")):
        return word + "es"

    if len(word) > 1 and word.endswith("y") and word[-2] not in "aeiou":
        return word[:-1] + "ies"

    return word + "s"

def normalize_cardinality(value: str) -> str:
    """
    Convert Draw.io cardinality labels into ONE or MANY.
    """
    value = value.strip().upper()

    if value == "1":
        return "ONE"

    if value in ("M", "N", "*"):
        return "MANY"

    return "UNKNOWN"

def generate_relationship(
        relationship, 
        warnings: list[str],
        entity_name_map: dict[str, str]
    ):

    if len(relationship.entities) != 2:
        warnings.append(
            f"Relationship '{relationship.name}' must connect exactly two entities."
        )
        return None

    if len(relationship.cardinalities) != 2:
        warnings.append(
            f"Relationship '{relationship.name}' does not have two cardinalities."
        )
        return None

    entity_a = relationship.entities[0]
    entity_b = relationship.entities[1]

    cardinality_a = normalize_cardinality(
        relationship.cardinalities[0]
    )

    cardinality_b = normalize_cardinality(
        relationship.cardinalities[1]
    )

    if "UNKNOWN" in (cardinality_a, cardinality_b):
        warnings.append(
            f"Unknown cardinality in relationship '{relationship.name}'."
        )
        return None

    # One-to-many: entity A is the many side.
    if cardinality_a == "MANY" and cardinality_b == "ONE":
        from_entity = entity_a
        to_entity = entity_b
        relationship_type = "ManyToOne"

    # One-to-many: entity B is the many side.
    elif cardinality_a == "ONE" and cardinality_b == "MANY":
        from_entity = entity_b
        to_entity = entity_a
        relationship_type = "ManyToOne"

    # One-to-one.
    elif cardinality_a == "ONE" and cardinality_b == "ONE":
        from_entity = entity_a
        to_entity = entity_b
        relationship_type = "OneToOne"

    # Many-to-many.
    elif cardinality_a == "MANY" and cardinality_b == "MANY":
        from_entity = entity_a
        to_entity = entity_b
        relationship_type = "ManyToMany"

    else:
        warnings.append(
            f"Unsupported cardinality in relationship '{relationship.name}'."
        )
        return None

    print("\n--- LOOKING UP RELATIONSHIP ---")
    print("From:", repr(from_entity))
    print("Available keys:", list(entity_name_map.keys()))

    normalized_from = entity_name_map[from_entity]
    normalized_to = entity_name_map[to_entity]

    field_name = to_camel_case(normalized_to)
    inverse_field_name = pluralize(to_camel_case(normalized_from))

    if relationship_type == "ManyToMany":
        field_name = pluralize(field_name)

    return {
        "type": relationship_type,
        "from": normalized_from,
        "to": normalized_to,
        "fieldName": field_name,
        "inverseFieldName": inverse_field_name
    }

def write_ergen_xml(
        parsed_diagram: ParsedDiagram,
        database_name: str,
        username: str,
        password: str,
        host: str,
        port: str
):

    warnings = list(parsed_diagram.warnings)

    # Map original Draw.io entity names to normalized Java class names.
    entity_name_map = {}

    used_entity_names = set()

    for entity in parsed_diagram.entities:

        normalized_name = to_pascal_case(entity.name)

        if normalized_name in used_entity_names:
            raise ValueError(
                f"Entity name conflict: '{entity.name}' becomes "
                f"'{normalized_name}', which is already used by another entity."
            )

        used_entity_names.add(normalized_name)
        entity_name_map[entity.name] = normalized_name

    print("\n--- ENTITY NAME MAP ---")
    print(entity_name_map)

    root = ET.Element(
        "database", 
        {
            "name": database_name,
            "username": username,
            "password": password,
            "host": host,
            "port": port
        }
    )

    for entity in parsed_diagram.entities:

        entity_element = ET.SubElement(
            root,
            "entity",
            {"name": entity_name_map[entity.name]}
        )

        seen_attributes = set()

        for attribute in entity.attributes:

            attribute_name = to_camel_case(attribute.name)

            if attribute_name in seen_attributes:
                warnings.append(
                    f"Attribute name conflict: '{attribute.name}' "
                    f"in entity '{entity.name}' becomes '{attribute_name}'."
                )
                continue

            seen_attributes.add(attribute_name)

            ET.SubElement(
                entity_element,
                "attribute",
                {
                    "name": attribute_name,
                    "type": attribute.data_type,
                    "primaryKey": str(attribute.primary_key).lower(),
                    "required": str(attribute.required).lower()
                }
            )

            if attribute.derived:
                warnings.append(
                    f"Derived attribute '{attribute.name}' in '{entity.name}' "
                    "is not supported by the current ERGen XML parser."
                )

            if attribute.multivalued:
                warnings.append(
                    f"Multivalued attribute '{attribute.name}' in '{entity.name}' "
                    "is not supported by the current ERGen XML parser."
                )

    for relationship in parsed_diagram.relationships:

        relationship_data = generate_relationship(
            relationship,
            warnings,
            entity_name_map
        )

        if relationship_data is not None:

            ET.SubElement(
                root,
                "relationship",
                relationship_data
            )

    ET.indent(root, space="    ")

    er_xml = ET.tostring(
        root,
        encoding="unicode",
        xml_declaration=False
    )

    return er_xml, warnings

    