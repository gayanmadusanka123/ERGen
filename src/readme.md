mvn clean package -DskipTests

- clean – removes previous build output.
- package – compiles and packages the application.
- -DskipTests – skips executing tests.

Get-ChildItem .\target\*.jar
confirms Maven generated the JAR file

to run the executable JAR\
E:\ERGen\
java -jar target\ERGen-1.0-SNAPSHOT.jar

add a jar file\
mvn clean package -DskipTests

check it\
Get-ChildItem target\*.jar

to run the executable jar file\
java -jar target\ERGen-1.0-SNAPSHOT.jar

build the java docker image\
docker build -t ergen-java-generator:1.0 .

make sure java generator exists\
docker images ergen-java-generator 