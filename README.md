

# 📦 Smart Microservices Inventory Manager (Hybrid AI)

> An enterprise-grade warehouse management platform that bridges traditional backend engineering with modern AI. It tracks complex stock levels and supplier logistics through standard CRUD operations, while featuring a Retrieval-Augmented Generation (RAG) search engine that allows users to query inventory using natural language.

## 🏗️ System Architecture

This project implements a hybrid microservices architecture, isolating the AI workload from traditional transactional data processing to ensure scalability and reliability.

* **Frontend Client:** Streamlit (Python) for rapid internal tooling and dashboarding.
* **Core Backend:** Java 21 & Spring Boot for robust REST API delivery and transaction management.
* **Relational Database:** PostgreSQL for ACID-compliant inventory and logistics tracking.
* **AI & Vector Engine:** LangChain and Pinecone Vector DB for orchestrating the RAG pipeline and semantic search.

## ✨ Key Features

* **Transactional Inventory Management (CRUD):** Secure, reliable tracking of warehouse stock, supplier data, and shipment statuses via robust Spring Boot REST APIs.
* **Natural Language Logistics Querying:** A sophisticated RAG pipeline allowing non-technical stakeholders to query complex data (e.g., *"Find all delayed shipments of fragile items"*).
* **High-Performance Hybrid Search:** Combines traditional SQL queries for exact matches with vector embeddings for semantic context.
* **Enterprise-Ready Testing:** Built with testability in mind, utilizing unit and functional testing strategies for critical data pipelines.

## 💻 Tech Stack

| Component | Technology |
| --- | --- |
| **Backend Framework** | Java, Spring Boot, Spring Web |
| **Frontend UI** | Python, Streamlit |
| **Databases** | PostgreSQL, Pinecone (Vector DB) |
| **AI / Machine Learning** | LangChain, LLMs (OpenAI/Local) |
| **Build & Deployment** | Maven, Docker (Planned) |

---

## 🚀 Getting Started

### Prerequisites

* Java 21+
* Maven 3.8+
* Python 3.9+
* PostgreSQL running locally or via Docker

### 1. Backend Setup (Spring Boot)

1. Navigate to the backend directory:
```bash
cd backend

```


2. Configure your database credentials in `src/main/resources/application.properties`:
```properties
spring.datasource.url=jdbc:postgresql://localhost:5432/inventory_db
spring.datasource.username=your_user
spring.datasource.password=your_password

```


3. Build and run the application:
```bash
mvn clean install
mvn spring-boot:run

```


*The backend will start on `http://localhost:8080*`

### 2. Frontend & AI Setup (Streamlit)

1. Navigate to the frontend directory:
```bash
cd frontend

```


2. Create a virtual environment and install dependencies:
```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt

```


3. Run the Streamlit dashboard:
```bash
streamlit run app.py

```


*The UI will be accessible at `http://localhost:8501*`

---

## 📡 API Reference

The backend exposes the following primary endpoints:

### Inventory (CRUD)

* `GET /api/v1/inventory/items` - Retrieve all inventory items.
* `POST /api/v1/inventory/items` - Add a new item to the warehouse.
* `PUT /api/v1/inventory/items/{id}` - Update stock levels or status.
* `DELETE /api/v1/inventory/items/{id}` - Remove an item.

### AI Assistant (RAG)

* `POST /api/v1/inventory/rag-query` - Accepts a natural language string, processes it through the LangChain orchestration layer, and returns actionable logistics data.

---

## 🧪 Testing Strategy

* **Unit Testing:** Implemented using JUnit 5 and Mockito to ensure core business logic and service layers function in isolation.
* **API Testing:** Integration tests for REST endpoints to validate request/response formatting and HTTP status codes.
* *(Note: Ensure tests are run via `mvn test` before submitting pull requests).*

## 🔮 Future Roadmap

* **Telemetry Integration:** Add Micrometer and Prometheus to track API latency, RAG query times, and operational metrics.
* **Dockerization:** Containerize both the Spring Boot backend and Streamlit frontend using `docker-compose` for seamless deployment.
* **Advanced Agentic Workflows:** Implement LangGraph to allow the AI to automatically draft re-order emails to suppliers when stock falls below thresholds.
