# NexusFlow - Project Setup Guide

## 🚀 Quick Start

This is a comprehensive setup for NexusFlow, a graph-based workflow orchestration platform.

### Project Structure

```
nexusflow-backend/      # Spring Boot backend (Java 21)
nexusflow-frontend/     # React + Vite frontend
nexusflow-ai/           # Python FastAPI AI service
docker-compose.yml      # Infrastructure setup
docker/                 # Docker initialization scripts
```

## Prerequisites

- Java 21 (JDK)
- Node.js 18+ and npm
- Python 3.11+
- Docker & Docker Compose
- Git

## Setup Instructions

### Option 1: Local Development (No Docker)

#### 1. Backend Setup

```bash
cd nexusflow-backend

# Install dependencies (Maven will auto-download)
mvn clean install

# Run the application
mvn spring-boot:run
```

Backend will start at: `http://localhost:8080`

#### 2. Frontend Setup

```bash
cd nexusflow-frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend will start at: `http://localhost:3000`

#### 3. AI Service Setup

```bash
cd nexusflow-ai

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the service
python main.py
```

AI Service will start at: `http://localhost:8001`

#### 4. Database Setup (PostgreSQL)

Install PostgreSQL locally and create the database:

```sql
CREATE USER nexusflow_user WITH PASSWORD 'nexusflow_password';
CREATE DATABASE nexusflow OWNER nexusflow_user;
```

Then run migrations (handled by Spring Boot JPA on startup).

#### 5. Cache Setup (Redis)

Install Redis and start the server:

```bash
redis-server
```

### Option 2: Docker Setup (Recommended)

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down
```

All services will be running:
- Backend: `http://localhost:8080`
- Frontend: `http://localhost:3000`
- AI Service: `http://localhost:8001`
- PostgreSQL: `localhost:5432`
- Redis: `localhost:6379`

## API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8080/api/swagger-ui.html`

## Environment Variables

Copy `.env.example` to `.env` and configure as needed:

```bash
cp .env.example .env
```

## Database Initialization

The database schema is automatically initialized by:
1. Docker: `docker/init-db.sql` runs on first PostgreSQL startup
2. Local: Spring Data JPA will create tables based on entity definitions

## Development Workflow

### Backend Development

```bash
cd nexusflow-backend

# Run tests
mvn test

# Build without running tests
mvn clean package -DskipTests

# Format code
mvn spotless:apply
```

### Frontend Development

```bash
cd nexusflow-frontend

# Run development server with hot reload
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

### AI Service Development

```bash
cd nexusflow-ai

# Run with hot reload using uvicorn
uvicorn main:app --reload --port 8001

# Test endpoints
curl http://localhost:8001/health
```

## Architecture Overview

### Backend (Spring Boot)

Core services:
- **AuthService**: JWT authentication
- **InitiativeService**: Initiative management
- **NodeService**: Workflow node management
- **DependencyService**: Graph dependency logic
- **PermissionService**: Role-based access control
- **WebSocketService**: Real-time updates

### Frontend (React)

Key components:
- Graph visualization (React Flow)
- Initiative dashboard
- Node editor
- Dependency manager
- Real-time notifications

### AI Service (Python/FastAPI)

Endpoints:
- `POST /generate-overview`: Generate natural language summary
- `GET /health`: Service health check

## Important Notes

- **Database**: PostgreSQL with UUID extensions
- **Cache**: Redis for rate limiting and session state
- **Real-time**: WebSockets for live graph updates
- **Authentication**: JWT tokens (24-hour expiration by default)
- **CORS**: Configured for localhost:3000 and localhost:3001

## Troubleshooting

### Backend won't start

```bash
# Clear Maven cache
mvn clean

# Check Java version
java -version  # Should be 21+

# Reset database
mvn spring-boot:run -Dspring-boot.run.arguments="--spring.jpa.hibernate.ddl-auto=create-drop"
```

### Frontend issues

```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Clear Vite cache
rm -rf node_modules/.vite
```

### Redis connection issues

```bash
# Check Redis is running
redis-cli ping  # Should return PONG

# Start Redis
redis-server
```

## Next Steps

1. ✅ Project Setup (Current)
2. Database schema validation
3. Implement authentication endpoints
4. Create basic initiative CRUD
5. Build graph visualization
6. Implement WebSocket real-time updates
7. AI overview feature integration

## Resources

- [Spring Boot Documentation](https://spring.io/projects/spring-boot)
- [React Documentation](https://react.dev)
- [React Flow Documentation](https://reactflow.dev)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

## License

MIT
