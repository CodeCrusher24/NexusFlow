# NexusFlow - Graph-Based Workflow Orchestration Platform

![Status](https://img.shields.io/badge/status-active-brightgreen)
![Java](https://img.shields.io/badge/Java-21-blue)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.2-green)
![React](https://img.shields.io/badge/React-18-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)

## 📋 Overview

**NexusFlow** is a revolutionary coordination platform that models organizational execution as a **dependency graph** instead of isolated tasks.

### The Problem

Organizations lose visibility of operational state because workflows are fragmented across:
- WhatsApp, Discord, Email
- Google Sheets & Forms
- Verbal communication

**Result**: Dependencies become invisible, bottlenecks hide, delays propagate silently.

### The Solution

NexusFlow provides **operational dependency visibility** through:
- ✅ Graph-based workflow modeling
- ✅ Real-time blocker detection
- ✅ Cascading impact visualization
- ✅ AI-powered operational summarization
- ✅ Built-in accountability

---

## 🎯 Core Concepts

### Initiative
Top-level operational container (e.g., Hackathon, Product Launch, Research Conference)

### Nodes
Operational units with progress tracking (Binary, Percentage, Quantitative, Multi-State)

### Dependencies
Directional relationships that propagate impact through the graph

### Real-Time Coordination
WebSocket-based live updates for collaborative workflow execution

---

## 🏗️ Architecture

### Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | React 18 + React Flow + Vite |
| **Backend** | Spring Boot 3.2 + Spring Security + WebSockets |
| **Database** | PostgreSQL 16 with UUID extensions |
| **Cache** | Redis 7 (rate limiting, session state) |
| **AI Service** | Python FastAPI (overview generation) |
| **Infrastructure** | Docker & Docker Compose |

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     React Frontend                           │
│              (Graph Visualization + UI)                      │
└────────────────────┬────────────────────────────────────────┘
                     │ REST/WebSocket
┌────────────────────▼────────────────────────────────────────┐
│                  Spring Boot Backend                         │
│  (Auth, Initiative, Node, Dependency, Permission Services)  │
└────┬─────────────────────────────────────────────────────┬──┘
     │ PostgreSQL                                           │ HTTP
     ▼                                                       ▼
   Users                                           ┌─────────────────┐
   Initiatives                                     │  Python FastAPI │
   Nodes                                           │  AI Service     │
   Dependencies                                    └─────────────────┘
     │ (Cached in)
     ▼
   Redis
   (Rate Limiting, Session State)
```

---

## 🚀 Quick Start

### Prerequisites
- Java 21+
- Node.js 18+
- Python 3.11+
- Docker & Docker Compose

### Option 1: Docker (Recommended)

```bash
docker-compose up -d

# All services start:
# - Backend: http://localhost:8080
# - Frontend: http://localhost:3000
# - AI Service: http://localhost:8001
```

### Option 2: Local Development

**Backend:**
```bash
cd nexusflow-backend
mvn spring-boot:run
```

**Frontend:**
```bash
cd nexusflow-frontend
npm install && npm run dev
```

**AI Service:**
```bash
cd nexusflow-ai
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

**Database & Cache:**
```bash
# PostgreSQL
psql -U nexusflow_user -d nexusflow < docker/init-db.sql

# Redis
redis-server
```

### Documentation

- **[Setup Guide](./SETUP.md)** - Detailed installation & configuration
- **[Architecture Doc](./NEXUSFLOW_MASTER_PROJECT_DOCUMENT.md)** - Full project specification

---

## 📦 Project Structure

```
nexusflow/
├── nexusflow-backend/          # Spring Boot backend
│   ├── pom.xml
│   ├── src/
│   │   ├── main/java/com/nexusflow/
│   │   │   ├── NexusFlowApplication.java
│   │   │   ├── auth/
│   │   │   ├── initiatives/
│   │   │   ├── nodes/
│   │   │   ├── dependencies/
│   │   │   └── websocket/
│   │   └── resources/
│   │       └── application.yml
│   └── Dockerfile
│
├── nexusflow-frontend/         # React frontend
│   ├── package.json
│   ├── vite.config.js
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx
│   │   ├── components/
│   │   ├── pages/
│   │   ├── store/
│   │   └── services/
│   └── index.html
│
├── nexusflow-ai/               # Python AI service
│   ├── requirements.txt
│   ├── main.py
│   ├── services/
│   ├── models/
│   └── Dockerfile
│
├── docker/
│   └── init-db.sql            # Database initialization
│
├── docker-compose.yml         # Infrastructure
├── SETUP.md                   # Setup guide
├── .env.example               # Environment template
└── .gitignore

```

---

## 🔄 Core Features (MVP)

### Phase 1: Foundations
- ✅ User authentication (JWT)
- ✅ Initiative management
- ✅ Invite links & member management
- ✅ Node CRUD operations

### Phase 2: Graph Engine
- ⏳ Dependency propagation logic
- ⏳ Blocker detection
- ⏳ Circular dependency prevention
- ⏳ Progress state transitions

### Phase 3: Frontend
- ⏳ Interactive graph visualization
- ⏳ Real-time node updates
- ⏳ Drag-and-drop editor
- ⏳ Progress tracking UI

### Phase 4: Real-Time
- ⏳ WebSocket synchronization
- ⏳ Live graph updates
- ⏳ Collaborative editing

### Phase 5: AI Integration
- ⏳ Operational summarization
- ⏳ Bottleneck detection
- ⏳ Recommendations engine
- ⏳ Redis caching

### Phase 6: Deployment
- ⏳ Docker containerization
- ⏳ Production deployment
- ⏳ Demo initiatives

---

## 🎓 What You'll Learn

This project demonstrates:
- 📊 **Graph Data Structures** - Dependency modeling & cycle detection
- 🔄 **Real-Time Systems** - WebSockets & live synchronization
- 🛡️ **Security** - JWT authentication & permission management
- 🗄️ **Database Design** - Complex relational schemas
- ⚡ **Caching Strategies** - Redis for performance
- 🤖 **AI Integration** - LLM-powered summarization
- 🐳 **DevOps** - Docker & containerization
- 🏗️ **System Design** - Microservices & scalability

---

## 🎯 Use Cases

### Student Organizations
- Hackathon coordination
- Fest management
- Club event planning

### Startups
- Product launch coordination
- Release management
- Cross-team dependencies

### NGOs
- Campaign coordination
- Volunteer management
- Project orchestration

### Internal Teams
- Operation coordination
- Workflow management
- Dependency visualization

---

## 🔐 Security Features

- ✅ JWT-based authentication
- ✅ Role-based access control (RBAC)
- ✅ Permission validation on all endpoints
- ✅ Password hashing (bcrypt)
- ✅ CORS configuration
- ✅ Rate limiting via Redis

---

## 📊 Database Schema

### Core Tables
- `users` - User accounts & authentication
- `initiatives` - Top-level coordination units
- `initiative_members` - User roles within initiatives
- `nodes` - Workflow nodes
- `node_dependencies` - Directed graph edges

All tables use UUID primary keys with PostgreSQL extensions.

---

## 🚦 API Endpoints (Preview)

```
Authentication
POST   /api/auth/signup
POST   /api/auth/login
POST   /api/auth/refresh

Initiatives
GET    /api/initiatives
POST   /api/initiatives
GET    /api/initiatives/{id}
PUT    /api/initiatives/{id}
DELETE /api/initiatives/{id}

Nodes
POST   /api/initiatives/{id}/nodes
GET    /api/initiatives/{id}/nodes
PUT    /api/nodes/{id}
DELETE /api/nodes/{id}

Dependencies
POST   /api/nodes/{id}/dependencies
DELETE /api/dependencies/{id}

AI
POST   /api/overviews/generate
GET    /api/overviews/{id}
```

Full API docs available at: `http://localhost:8080/api/swagger-ui.html`

---

## 🛠️ Development

### Code Style

- **Backend**: Google Java Style Guide
- **Frontend**: Prettier + ESLint
- **Python**: PEP 8

### Testing

```bash
# Backend tests
cd nexusflow-backend
mvn test

# Frontend tests
cd nexusflow-frontend
npm test

# AI Service tests
cd nexusflow-ai
pytest
```

---

## 📈 Performance Considerations

- **Graph Caching**: Frequently accessed graphs cached in Redis
- **Query Optimization**: Indexed foreign keys & materialized views
- **Real-Time Throttling**: WebSocket message throttling (100ms)
- **Lazy Loading**: Frontend loads graph nodes progressively
- **AI Caching**: Overview results cached for 24 hours

---

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Write tests
4. Submit a pull request

---

## 📝 License

MIT License - See LICENSE file for details

---

## 🎬 Next Steps

1. **Complete Setup**: Follow [SETUP.md](./SETUP.md)
2. **Database Design**: Validate schema in Phase 1
3. **Backend Scaffolding**: Create service layer
4. **Frontend Basics**: Build dashboard UI
5. **Integration**: Connect frontend to backend
6. **Real-Time**: Add WebSocket features
7. **AI**: Implement overview generation
8. **Deploy**: Containerize & deploy

---

## 📞 Support

For issues & questions:
- Create a GitHub issue
- Check the [Setup Guide](./SETUP.md)
- Review [Project Spec](./NEXUSFLOW_MASTER_PROJECT_DOCUMENT.md)

---

**Built with ❤️ for better organizational coordination**
