package com.ergen.parser;

import com.ergen.model.Attribute;
import com.ergen.model.Entity;
import com.ergen.model.Relationship;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class XmlParserTest {

    @TempDir
    Path tempDir;

    private  Path createTestXml() throws IOException {

        String xml = """
                <?xml version="1.0" encoding="UTF-8"?>
                <model>
                    <entities>
                        <entity name="Student">
                            <attribute name="id"
                                       type="Integer"
                                       primaryKey="true"
                                       required="true"/>
                            <attribute name="name"
                                       type="String"
                                       primaryKey="false"
                                       required="true"/>
                        </entity>

                        <entity name="Course">
                            <attribute name="courseId"
                                       type="Integer"
                                       primaryKey="true"
                                       required="true"/>
                        </entity>
                    </entities>

                    <relationships>
                        <relationship type="OneToMany"
                                      from="Student"
                                      to="Course"
                                      fieldName="courses"
                                      inverseFieldName="student"/>
                    </relationships>
                </model>
                """;

        Path xmlFile = tempDir.resolve("test-model.xml");
        Files.writeString(xmlFile, xml);

        return xmlFile;
    }

    @Test
    void shouldParseEntities() throws  Exception{

        XmlParser parser = new XmlParser(createTestXml().toString());

        List<Entity> entities = parser.getEntities();

        assertEquals(2, entities.size());

        assertEquals("Student", entities.get(0).getName());
        assertEquals("Course", entities.get(1).getName());
    }

    @Test
    void shouldParseAttributes() throws Exception {

        XmlParser parser = new XmlParser(
                createTestXml().toString()
        );

        List<Entity> entities = parser.getEntities();

        Entity student = entities.get(0);
        List<Attribute> attributes = student.getAttributes();

        assertEquals(2, attributes.size());

        assertEquals("id", attributes.get(0).getName());
        assertEquals("Integer", attributes.get(0).getType());

        assertTrue(attributes.get(0).isPrimaryKey());
        assertTrue(attributes.get(0).isRequired());

        assertEquals("name", attributes.get(1).getName());
        assertFalse(attributes.get(1).isPrimaryKey());
    }

    @Test
    void shouldParseRelationships() throws Exception {

        XmlParser parser = new XmlParser(
                createTestXml().toString()
        );

        List<Relationship> relationships =
                parser.getRelationships();

        assertEquals(1, relationships.size());

        Relationship relationship = relationships.get(0);

        assertEquals("OneToMany", relationship.getType());
        assertEquals("Student", relationship.getFrom());
        assertEquals("Course", relationship.getTo());
        assertEquals("courses", relationship.getFieldName());

    }

    @Test
    void shouldAssociateRelationshipsWithEntities() throws Exception {

        XmlParser parser = new XmlParser(
                createTestXml().toString()
        );

        List<Entity> entities = parser.getEntities();

        assertEquals(1, entities.get(0).getRelationships().size());
        assertEquals(1, entities.get(1).getRelationships().size());
    }

    @Test
    void shouldThrowExceptionForMissingXmlFile() {

        Path missingFile = tempDir.resolve("missing.xml");

        assertThrows(
                IOException.class,
                () -> new XmlParser(missingFile.toString())
        );
    }
}
