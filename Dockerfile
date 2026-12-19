# Stage 1: Build the Java application
FROM maven:3.9-eclipse-temurin-21 AS build

WORKDIR /app

COPY pom.xml .
COPY src ./src

RUN mvn clean package -DskipTests

# Stage 2: Run the application
FROM eclipse-temurin:21-jre

WORKDIR /app

COPY --from=build /app/target/ERGen-1.0-SNAPSHOT.jar app.jar

ENV ERGEN_INPUT_XML=/app/input/model.xml
ENV AI_PLANNER_URL=http://ai-service:8000/plan

CMD ["java", "-jar", "app.jar"]
