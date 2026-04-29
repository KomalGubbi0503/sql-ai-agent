# ⚡ SQL AI Developer Agent

> **Talk to your database in plain English. Get instant, safe, structured results.**

An intelligent SQL assistant that bridges the gap between natural language and database querying. Upload any SQLite database or CSV file, ask questions the way you think, and get production-quality SQL with clean, formatted results — no SQL knowledge required.



---

## 📌 What Problem Does This Solve?

Most people who work with data — analysts, product managers, business teams — are blocked by one thing: they cannot write SQL. On the other side, developers who can write SQL spend time on repetitive query work instead of higher-value tasks.

**SQL AI Agent removes that barrier entirely.** It reads your database schema automatically, understands what you are asking, generates optimized SQL, executes it securely, and returns clean results — all through a conversational interface.

---

## 🚀 Key Features

| Feature | Description |
|---|---|
| 🧠 Natural Language → SQL | Converts plain English questions into accurate, optimized SQL queries |
| 📂 Flexible File Upload | Upload `.db` files directly or CSVs that are auto-converted into queryable tables |
| 🔍 Schema Intelligence | Dynamically reads and explains any database schema — explore unfamiliar datasets instantly |
| 🎯 Intent Detection | Automatically decides whether to return SQL only, results only, or both based on your phrasing |
| 🔐 Role-Based Access Control | Admin mode unlocks write operations (UPDATE / DELETE / DROP); user mode is read-only by design |
| 🛡️ Prompt Injection Defense | Built-in security layer blocks malicious inputs and unsafe raw SQL in user mode |
| ⚡ SQL Formatting & Optimization | Queries are cleaned, formatted, and optimized before execution |
| 📊 Structured Output | Results displayed in clean, readable table format |

---

## 🧠 How It Works

```
User Input (Natural Language)
        │
        ▼
┌─────────────────────┐
│   Intent Detection  │  ← Determines: SQL only / Result only / Both
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│  Schema Extraction  │  ← Dynamically reads DB structure at runtime
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│   LLM SQL Generator │  ← OpenRouter API generates context-aware SQL
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│  Validation Layer   │  ← Sanitizes, formats, and checks query safety
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│  Safe SQL Executor  │  ← Executes in controlled, sandboxed environment
└─────────────────────┘
        │
        ▼
  Formatted Results (Table / SQL / Explanation)
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| UI Framework | Streamlit |
| Database | SQLite |
| Data Processing | Pandas |
| LLM Backend | OpenRouter API |
| Security | Custom prompt injection defense + query validation |

---

## 📂 Supported Input Formats

- **SQLite Database** (`.db`) — Upload directly and start querying immediately
- **CSV Files** — Automatically converted into structured SQLite tables on upload

---

## 🧪 Example Queries

These are real inputs the agent understands and handles:

```
"Show me the top 5 customers by total orders"
"What is the average order value this month?"
"Only give me the SQL to calculate total revenue"
"Explain what tables are in this database"
"Which products have not been ordered in the last 30 days?"
```

The agent detects intent from phrasing — if you say *"only sql"*, it returns just the query. If you ask a question naturally, it returns results directly.

---

## 🔐 Security Architecture

Security is built into the core, not added as an afterthought:

- **User Mode** — Read-only by default. Raw SQL input is blocked. All queries go through the validation pipeline.
- **Admin Mode** — Password-protected. Unlocks write operations (UPDATE, DELETE, DROP) for authorized users only.
- **Prompt Injection Defense** — Dedicated layer detects and blocks attempts to manipulate the LLM into generating harmful queries.
- **Query Validation** — Every generated query is sanitized and checked before execution.

---

## 🎯 Use Cases

- **Non-technical teams** querying business databases without writing SQL
- **Data analysts** speeding up exploratory analysis on new datasets
- **Students and learners** understanding SQL interactively by seeing generated queries
- **Developers** rapidly exploring unfamiliar database schemas during onboarding

---

## ▶️ Getting Started

### Prerequisites

- Python 3.10 or higher
- An [OpenRouter](https://openrouter.ai/) API key

---

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/sql-ai-agent.git
cd sql-ai-agent
```

### 2. Create and Activate Virtual Environment

```bash
# Create environment
python -m venv venv

# Activate — Windows
venv\Scripts\activate

# Activate — macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_api_key_here
ADMIN_PASSWORD=your_secure_password
```

### 5. Launch the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## ⚠️ Current Limitations

| Limitation | Notes |
|---|---|
| SQLite only | MySQL and PostgreSQL support planned for next release |
| Schema-dependent accuracy | LLM performance improves with descriptive column names |
| Single-user session | Multi-user authentication on the roadmap |

---

## 📈 Roadmap

- [ ] Data visualization (charts and graphs from query results)
- [ ] Conversational chat-style interface with query history
- [ ] MySQL and PostgreSQL support
- [ ] Query result caching for performance
- [ ] Multi-user authentication system
- [ ] Export results to CSV / Excel

---

## ⭐ Support

If this project helped you or impressed you, consider giving it a star — it helps others discover it and motivates continued development.

---

*Built with curiosity, engineered with care.*