# DataPilot — Intelligent Natural Language Data Analyst

DataPilot is an AI-powered data analytics application that allows users to query a PostgreSQL database using natural language.

Instead of manually writing SQL, users can ask questions such as:

- How many customers are there in each city?
- Which product has the highest price?
- Show all pending orders.
- What is the total quantity of products sold?

DataPilot converts these questions into SQL, validates the generated queries, executes them against PostgreSQL, and presents the results with visualizations and AI-generated insights.

## Features

- **Natural Language to SQL:** Convert everyday questions into PostgreSQL queries using Google Gemini.
- **Schema-Aware Generation:** Retrieve database tables, columns, and relationships to provide context to the LLM.
- **SQL Validation:** Parse and validate generated SQL using SQLGlot before execution.
- **Read-Only Execution:** Restrict database access to read-only operations.
- **Conversational Analytics:** Ask follow-up questions using recent conversation context.
- **Automatic Visualization:** Generate charts from query results using Plotly.
- **AI-Generated Insights:** Summarize results, identify patterns, and highlight useful observations.
- **Evaluation Framework:** Benchmark generated answers against expected database results.

## Architecture

```mermaid
flowchart TD
    A["User Question"] --> B["Streamlit Interface"]
    B --> C["Query Service"]
    C --> D["Schema Inspector"]
    D --> E["LangChain SQL Pipeline"]
    E --> F["Google Gemini"]
    F --> G["Structured SQL Response"]
    G --> H["SQLGlot Validator"]
    H --> I["Read-Only Query Executor"]
    I --> J[("PostgreSQL")]
    J --> K["Query Results"]
    K --> L["AI Insights"]
    K --> M["Plotly Visualizations"]
    L --> N["Streamlit Response"]
    M --> N
```

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.11 |
| Package Management | UV |
| LLM | Google Gemini |
| LLM Framework | LangChain |
| Pipeline Composition | LangChain Expression Language (LCEL) |
| Database | PostgreSQL 17 |
| Database Connectivity | SQLAlchemy, Psycopg |
| SQL Validation | SQLGlot |
| Frontend | Streamlit |
| Visualization | Plotly |
| Data Processing | Pandas |
| Configuration | Python Dotenv, Pydantic |
| Containerization | Docker, Docker Compose |
| Testing | Pytest |
| Code Quality | Ruff |

## Project Structure

```text
datapilot/
├── app/
│   ├── core/
│   │   ├── config.py
│   │   └── database.py
│   ├── database/
│   │   ├── schema.py
│   │   └── executor.py
│   ├── llm/
│   │   ├── model.py
│   │   ├── prompts.py
│   │   ├── schemas.py
│   │   └── sql_chain.py
│   ├── services/
│   │   ├── query_service.py
│   │   └── analysis_service.py
│   ├── validators/
│   │   └── sql_validator.py
│   ├── ui/
│   │   └── charts.py
│   └── main.py
├── data/
│   ├── seed.sql
│   └── create_readonly_role.sql
├── evaluation/
│   ├── benchmark.json
│   ├── evaluate.py
│   └── evaluation_report.json
├── tests/
│   └── test_sql_validator.py
├── .env.example
├── .gitignore
├── compose.yaml
├── pyproject.toml
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11
- [UV](https://docs.astral.sh/uv/)
- Docker Desktop
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/DataPilot.git
cd DataPilot
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=your_gemini_api_key

POSTGRES_USER=datapilot_user
POSTGRES_PASSWORD=your_admin_password
POSTGRES_DB=datapilot

DATABASE_URL=postgresql+psycopg://datapilot_readonly:your_readonly_password@localhost:5432/datapilot

GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace the placeholder values with your credentials. Never commit your `.env` file.

### 4. Start PostgreSQL

```bash
docker compose up -d
```

Check that the database container is running:

```bash
docker compose ps
```

### 5. Initialize the database

Create the sample database tables and populate them:

```powershell
Get-Content .\data\seed.sql | docker exec -i datapilot-db psql -U datapilot_user -d datapilot
```

Create the read-only database role:

```powershell
Get-Content .\data\create_readonly_role.sql | docker exec -i datapilot-db psql -U datapilot_user -d datapilot
```

Make sure the read-only password in `.env` matches the password configured in the SQL script.

### 6. Launch DataPilot

```bash
uv run python -m streamlit run app/main.py
```

Open the local URL displayed in your terminal.

## How It Works

1. **Question Processing:** The user submits a natural-language question through Streamlit.
2. **Schema Retrieval:** SQLAlchemy inspects the PostgreSQL database and retrieves its schema.
3. **SQL Generation:** LangChain combines the database schema, conversation history, and user question into a prompt for Gemini.
4. **Structured Output:** Gemini returns a SQL query and a brief explanation using a Pydantic output schema.
5. **SQL Validation:** SQLGlot parses the generated query and checks that it is an allowed read-only query referencing permitted tables.
6. **Query Execution:** The validated SQL is executed using SQLAlchemy with database-level read-only transaction settings and a statement timeout.
7. **Analysis:** Query results are passed to the analysis service for concise AI-generated insights.
8. **Visualization:** Pandas and Plotly are used to present the results in a suitable chart when possible.

## Evaluation

DataPilot includes a benchmark-based evaluation script that measures:

- Query execution success rate
- Exact answer accuracy
- Value-based answer accuracy
- Average response latency

Run the evaluation:

```bash
uv run python -m evaluation.evaluate
```

The detailed results are saved to:

```text
evaluation/evaluation_report.json
```

Run the test suite:

```bash
uv run pytest
```

## Security Considerations

- Generated SQL is validated before execution.
- Only permitted tables are allowed.
- Multiple SQL statements are rejected.
- Database access uses a dedicated read-only PostgreSQL role.
- Transactions use PostgreSQL read-only settings.
- Query execution has a statement timeout.
- Environment variables are used for sensitive credentials.

These controls provide multiple layers of protection, although SQL validation and read-only database permissions should not be treated as a complete security guarantee.

## Future Improvements

Potential areas for further development include:

- More comprehensive SQL generation benchmarks.
- Improved handling of ambiguous questions.
- More advanced conversational context management.
- Query optimization and performance monitoring.
- Improved visualization selection.

---

**DataPilot** — Ask questions. Explore data. Discover insights.