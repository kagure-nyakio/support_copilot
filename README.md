# Omnichannel Support & Returns Copilot

An AI-powered customer support triage and RAG copilot built with Python, FastAPI, SQLModel, and PostgreSQL (`pgvector`). It ingests support tickets across channels (Email, Slack, WhatsApp, Zendesk), classifies intent and urgency, retrieves grounded answers from company documentation, enforces safety/approval guardrails, and dispatches replies back to the originating channel.

## System Architecture

```mermaid
flowchart LR
    subgraph Channels ["Omnichannel Inputs & Replies"]
        direction TB
        Email["Email (IMAP / SMTP)"]
        Slack["Slack Events API"]
        WA["WhatsApp Cloud / Twilio"]
        ZD["Zendesk Webhooks"]
    end

    subgraph API ["FastAPI Ingestion Layer"]
        Webhook["POST /webhooks/{channel}<br/>(Signature Auth & Normalize)"]
        Queue["Redis Queue"]
    end

    subgraph Workers ["Async AI & Triage Pipeline"]
        GuardIn["Input Guardrails<br/>(PII Redaction & Injection Check)"]
        Router["Triage & Intent Router<br/>(Structured JSON Output)"]
        Agent["LangGraph Agent Loop"]
        RAG["Hybrid Search<br/>(pgvector + Full-Text)"]
        MCP["MCP Tool Server<br/>(Order & Refund Lookup)"]
        Critic["Policy Critic & Output Guard"]
        HITL{"Refund >= \$500?"}
    end

    subgraph Storage ["Unified Data & Observability"]
        PG[("PostgreSQL 16 + pgvector<br/>Tickets, Chunks, Checkpoints, Usage")]
        UI["Streamlit Ops & Cost UI<br/>(Human Approval Queue)"]
        Trace["Langfuse Tracing & Evals"]
    end

    Channels <-->|"Two-Way Routing"| Webhook
    Webhook -->|"Save Ticket"| PG
    Webhook -->|"Enqueue Job ID"| Queue
    Queue --> GuardIn --> Router --> Agent
    Agent <--> RAG
    Agent <--> MCP
    RAG <--> PG
    Agent --> Critic --> HITL
    HITL -->|"Yes (Pause)"| UI
    UI -->|"Approve / Reject"| HITL
    HITL -->|"No / Approved"| Webhook
    Workers -.->|"Tokens, Cost & Spans"| Trace
    Workers -.->|"Log Telemetry"| PG
