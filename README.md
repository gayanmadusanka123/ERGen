# ERGen – AI-Powered Application Generator

ERGen is an AI-powered application generation platform that transforms Entity-Relationship (ER) models into fully functional web applications.

It combines ER diagram conversion, AI-assisted UI planning, and automated code generation to simplify the software development process.

Instead of manually creating backend APIs, frontend pages, and database structures, developers can provide an ER model and let ERGen generate the application.

## Key Features

- **ER Diagram Conversion:** Convert Draw.io ER diagrams into ERGen-compatible XML.
- **AI-Powered UI Planning:** Use Google Gemini to analyze the data model and generate UI specifications.
- **Backend Code Generation:** Automatically generate Spring Boot backend applications.
- **Frontend Code Generation:** Generate Angular frontend pages and components.
- **Docker Support:** Run ERGen services using Docker containers.
- **Microservice-Based Architecture:** Separate services for AI planning, diagram conversion, and code generation.
- **Automated CI/CD:** GitHub Actions workflows for testing, building, and publishing Docker images.

## Architecture

ERGen consists of three main services:

### 1. Draw.io Converter
Converts ER diagrams created using Draw.io into ERGen XML.

**Technology:**
- Python
- FastAPI

**Port:** `8001`

### 2. AI Planner
Analyzes the ERGen XML model and generates UI specifications using Google Gemini.

**Technology:**
- Python
- FastAPI
- Google Gemini
- Instructor
- Pydantic

**Port:** `8000`

### 3. Java Code Generator
Processes ERGen XML and AI-generated UI specifications to generate the backend and frontend application.

**Technology:**
- Java 21
- Maven
- Spring Boot
- FreeMarker
- Angular

## Technology Stack

| Category | Technologies |
|---|---|
| Backend Generation | Java, Spring Boot |
| Frontend Generation | Angular |
| AI Integration | Google Gemini, Instructor |
| AI Service | Python, FastAPI |
| Diagram Conversion | Python, FastAPI |
| Template Engine | FreeMarker |
| Containerization | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry (GHCR) |
| Testing | JUnit 5, Pytest |

## Project Structure

```text
ERGen/
│
├── ai-service/
│   ├── app/
│   ├── tests/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── drawio-converter/
│   ├── app/
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
│
├── src/
│   └── main/
│       └── java/
│
├── input/
│   └── model.xml
│
├── output/
│
├── .github/
│   └── workflows/
│
├── Dockerfile
├── docker-compose.yml
├── pom.xml
└── README.md
```

## Getting Started

### Prerequisites

Install the following software:

- [Git](https://git-scm.com/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [Java 21](https://adoptium.net/) (for running the generator outside Docker)
- [Maven](https://maven.apache.org/) (for building from source outside Docker)

You will also need a Google Gemini API key to use the AI planning service.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/ERGen.git
```

```bash
cd ERGen
```

### 2. Configure the Environment

Configure the required Gemini API key using the environment variable expected by the AI service.

Keep API keys in your local environment or an untracked `.env` file.

**Never commit API keys or other secrets to GitHub.**

### 3. Prepare the ER Model

Place your ERGen-compatible XML model at:

```text
input/model.xml
```

Alternatively, use the Draw.io Converter service to convert a supported Draw.io ER diagram into ERGen XML.

### 4. Build and Start the Services

Build and start the Docker services:

```bash
docker compose up --build
```

The AI Planner and Draw.io Converter APIs will be available at:

- AI Planner: http://localhost:8000
- AI Planner API Documentation: http://localhost:8000/docs
- Draw.io Converter: http://localhost:8001
- Draw.io Converter API Documentation: http://localhost:8001/docs

### 5. Generate the Application

Run the Java Generator:

```bash
docker compose run --rm java-generator
```

The generator processes the input model and produces the generated application in the output directory.

> Note: The Java Generator is an on-demand container, while the AI Planner and Draw.io Converter run as API services.

## Docker Images

ERGen publishes its Docker images through GitHub Container Registry.

Replace `YOUR_GITHUB_USERNAME` with the GitHub account that owns the packages.

### Pull the Images

**Java Generator**

```bash
docker pull ghcr.io/YOUR_GITHUB_USERNAME/ergen-java-generator:latest
```

**AI Planner**

```bash
docker pull ghcr.io/YOUR_GITHUB_USERNAME/ergen-ai-service:latest
```

**Draw.io Converter**

```bash
docker pull ghcr.io/YOUR_GITHUB_USERNAME/ergen-drawio-converter:latest
```

The repository's Docker Compose configuration is recommended for running the services together because it manages their configuration and networking.

## API Documentation

Both Python services provide interactive API documentation through Swagger UI.

| Service | Documentation |
|---|---|
| AI Planner | `http://localhost:8000/docs` |
| Draw.io Converter | `http://localhost:8001/docs` |

## Testing

ERGen uses automated tests to validate its components.

- **Java Generator:** JUnit 5
- **AI Planner:** Pytest
- **Draw.io Converter:** Pytest

Tests are executed automatically through GitHub Actions.

## CI/CD Pipeline

ERGen uses GitHub Actions to automate the development and delivery process.

The workflows include:

1. Java Generator CI – builds the Java project and executes unit tests.
2. AI Planner CI – runs automated tests for the AI service.
3. Draw.io Converter CI – runs automated tests for diagram conversion.
4. Docker CI – builds all Docker images to verify container configurations.
5. Docker Publish – builds and publishes Docker images to GitHub Container Registry.

Published Docker packages are available through the repository's **Packages** section.

## Future Improvements

- AI-assisted generation of more advanced frontend layouts.
- Improved ER diagram recognition and conversion.
- More database support.
- Enhanced authentication and authorization generation.
- Cloud-based deployment.
- A user-friendly web interface for the entire generation process.

## Contributing

Contributions, suggestions, and bug reports are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

## License

A license has not yet been specified. Check the repository for licensing information before using or redistributing this project.

---

**ERGen – Turning ER Models into Applications with AI.**
