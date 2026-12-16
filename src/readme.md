mvn clean package -DskipTests

- clean – removes previous build output.
- package – compiles and packages the application.
- -DskipTests – skips executing tests.

Get-ChildItem .\target\*.jar
confirms Maven generated the JAR file