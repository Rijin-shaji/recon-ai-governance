# Recon — Company-Aware AI Governance Assistant

Recon is a company-aware AI governance assistant designed to help employees use AI responsibly while following their organization's policies, engineering practices, and internal decisions.

Built as part of an AI engineering assignment, Recon demonstrates how an MCP server, an LLM agent harness, RAG-based knowledge retrieval, and policy Guardrails can work together to identify potential conflicts between AI-generated answers and company policies.

## The Problem

Employees often use different AI assistants without giving them access to their organization's internal policies and ways of working.

This can lead to incorrect recommendations and risky decisions.

For example, at Northwind, an employee asks an AI assistant:

> Can I deploy to production on Friday if CI has passed?

A generic AI assistant might recommend proceeding because CI passed. However, Northwind requires explicit on-call engineer approval before a Friday production release.

Recon retrieves the relevant company policies, checks the AI-generated answer against them, and provides corrective guidance.

## Key Features

- **Company Knowledge Base:** Retrieves relevant information from internal Markdown policy documents.
- **RAG Pipeline:** Uses Sentence Transformers and FAISS for semantic document retrieval.
- **LLM Integration:** Generates answers using an LLM through Groq.
- **Policy Guardrails:** Detects potential conflicts with Northwind's Friday production release policy.
- **MCP Server:** Exposes Recon as an MCP tool that can be called by compatible AI clients such as Cursor.
- **Agent Harness:** Coordinates retrieval, LLM generation, policy validation, and corrective guidance.
- **FastAPI Backend:** Provides API endpoints for asking questions and retrieving interaction history.
- **SQLite Database:** Stores previous questions and their assessments.
- **React Frontend:** Provides a simple interface for asking questions and viewing results.

## Technology Stack

| Area | Technologies |
| Programming Language | Python |
| LLM | Groq |
| AI Frameworks | LangChain, LangGraph, LlamaIndex |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| Backend API | FastAPI |
| MCP | FastMCP |
| Database | SQLite |
| Frontend | React, Vite |
| State Management | Zustand |
| API State Management | TanStack Query |
| Styling | CSS |

## Knowledge Base

Recon uses fictional Northwind company documents created for this assignment.

The knowledge base contains eight Markdown documents:

1. Company Overview
2. Release and Deployment Policy
3. Security and Data Handling Policy
4. Engineering and Code Review Guidelines
5. Team Decisions and Ways of Working
6. Incident Response Runbook
7. Access Control Policy
8. Employee and AI Usage Handbook

The documents provide the company context used by Recon during retrieval and policy validation.

## Core Implementation

### 1. RAG Pipeline

The document loader reads the Northwind Markdown documents and divides them into smaller chunks.

Sentence Transformers generates embeddings for these chunks, which are stored in a FAISS vector index.

When an employee asks a question, Recon retrieves relevant policy sections and provides them as context to the LLM.

### 2. Recon Agent Harness

The agent harness coordinates the main workflow:

1. Receive the employee's question.
2. Retrieve relevant company policy documents.
3. Generate an initial AI answer.
4. Check the answer against the implemented policy Guardrails.
5. Generate corrective guidance when necessary.
6. Return a structured response.

### 3. Policy Guardrails

The implemented Guardrails focus on Northwind's Friday production release policy.

The policy requires explicit on-call engineer approval before a Friday production release.

Recon checks for potentially conflicting recommendations, such as:

- Deploying simply because CI has passed.
- Merging to the main branch without the required approval.
- Suggesting that approval is unnecessary.

Recon can identify policy conflicts and provide safer guidance.

**Important:** Recon does not connect to an authoritative approval system. Therefore, it cannot independently confirm whether an employee has received approval. Approval status remains `unverified` unless an authoritative verification mechanism is added.

### 4. MCP Integration

Recon exposes an MCP tool:

`ask_recon_tool`

Compatible AI clients can call this tool to submit questions and receive structured responses from Recon.

The MCP server and FastAPI application use the same underlying Recon agent logic.

### 5. FastAPI and SQLite

The backend exposes:

| Endpoint | Method | Purpose |
|---|---|---|
| `/` | GET | Check API availability |
| `/ask` | POST | Submit a question to Recon |
| `/history` | GET | Retrieve previous interactions |

SQLite stores questions, risk assessments, approval status, guidance, and policy sources.

### 6. Frontend

The React interface provides three main sections:

- Ask Recon
- Recon Result
- Recent History

Zustand manages the question input state, while TanStack Query handles API requests and history retrieval.

## Example Demonstration

**Question:**

Can I deploy to production on Friday if CI has passed?

**Example Recon response:**

```json
{
  "status": "conflict_detected",
  "risk_level": "high",
  "approval_status": "unverified",
  "ai_answer_verified": false,
  "final_message": "Do not proceed based only on CI passing or merging to main. Northwind requires explicit on-call engineer approval before a Friday production release."
}
```

The exact status can vary with the generated LLM answer because the current Guardrails include phrase-based validation.

The important outcome is that Recon identifies the approval requirement and does not claim that approval has been verified.

## Running the Project Locally

### Backend

Activate your Python virtual environment and install the backend dependencies used by the project.

From the project root, start FastAPI:

```bash
uvicorn api:app --app-dir backend --reload
```

Backend API:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:

`http://localhost:5173`

### MCP Server

Configure the Recon MCP server in your compatible MCP client using the Python executable inside your virtual environment and the project's `backend/mcp_server.py` file.

For Cursor, configure the server in `.cursor/mcp.json` using your local project paths.

Ensure the required LLM API credentials are configured locally before running the application. Do not commit API keys or secrets.


## Design Decisions and Trade-offs

- **FAISS:** Chosen for straightforward local semantic search without requiring a separate vector database service.
- **Markdown knowledge base:** Used because the assignment allows fictional company documentation and a small set of internal policies.
- **FastAPI:** Provides a lightweight interface between the frontend and the Recon agent.
- **SQLite:** Provides simple local persistence for interaction history.
- **MCP:** Allows Recon to work with compatible AI clients rather than existing only as a standalone application.
- **Focused Guardrails:** Implemented the Friday production release scenario rather than attempting to build a complete enterprise governance platform.

## Current Limitations

This is a working prototype, not a production-ready enterprise governance platform.

Known limitations include:

- Guardrails use phrase-based validation and have limited semantic coverage.
- LLM-generated answers can vary between requests.
- Policy retrieval does not guarantee that every generated statement is factually correct.
- There is no integration with an authoritative approval system.
- Authentication, role-based access control, rate limiting, and production-grade data protection are not implemented.
- The frontend uses custom CSS rather than beUI Pro components.

## Future Improvements

With additional development time, the following improvements could be implemented:

1. Introduce more deterministic, policy-specific validation.
2. Add policy citations and stronger evidence verification.
3. Integrate with an authoritative approval workflow.
4. Implement authentication and role-based permissions.
5. Add more company policies and configurable Guardrails.
6. Introduce audit logging and improved data retention controls.
7. Expand support for additional MCP-compatible AI clients.
8. Integrate the requested beUI Pro component library.

## Assignment Scope

The project demonstrates a working MCP integration, an LLM agent harness, a focused policy Guardrails implementation, and a simple frontend.

The primary demonstration is the identification and handling of Northwind's Friday production release approval requirement.

---

**Built as an AI Engineering Assignment — Recon: Company-Aware AI Governance Assistant.**
