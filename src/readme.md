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

to run the Generator docker container\
docker run --rm `
  --name ergen-java-container `
-v "${PWD}/input:/app/input" `
  -v "${PWD}/output:/app/output" `
-e ERGEN_INPUT_XML=/app/input/model.xml `
  -e AI_PLANNER_URL=http://host.docker.internal:8000/plan `
ergen-java-generator:1.0

verify docker compose can see the services\
git check-ignore .env
docker compose config --services

build all three services\
docker compose build