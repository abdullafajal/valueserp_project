# ValueSERP Search — DRF API + Tabulator.js

A Django REST Framework web application that integrates with the [ValueSERP API](https://app.valueserp.com/playground) to perform multiple search queries simultaneously, display results in interactive Tabulator tables with **header filter hot search**, and export to CSV.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/DRF-3.17-ff1709?logo=django&logoColor=white)
![Tabulator](https://img.shields.io/badge/Tables-Tabulator_6.3-206bc4)

---

## Features

- **DRF REST API** — All search logic runs through Django REST Framework API endpoints
- **drf-spectacular API Docs** — Auto-generated Swagger UI at `/api/docs/` and ReDoc at `/api/redoc/`
- **Multi-Query Search** — Input up to 5 search queries at once, fetches up to 100 results per query
- **Tabulator.js Tables** — Interactive tables with **header filter hot search** (type-to-filter per column), sorting, and pagination
- **CSV Export** — One-click streaming CSV download via `StreamingHttpResponse`
- **Error Handling** — Validates inputs and handles API key issues, rate limits, timeouts, empty results
- **Tabler UI** — Clean, professional light theme using Tabler CSS framework (no custom CSS). This is alternative to bootstrap and I like it.

---

## Tech Stack

| Layer          | Technology                     |
|----------------|--------------------------------|
| Backend        | Python 3.10+, Django 5.2       |
| API Layer      | Django REST Framework 3.17     |
| API Docs       | drf-spectacular (OpenAPI 3)    |
| Frontend       | Tabler UI (CDN), Tabulator.js 6.3 (CDN) |
| External API   | ValueSERP REST API             |
| HTTP Client    | `requests` library             |

---

## API Endpoints

| Method | Endpoint                    | Description                         |
|--------|-----------------------------|-------------------------------------|
| POST   | `/api/search/`              | Search 1–5 queries via ValueSERP    |
| GET    | `/api/search/download-csv/` | Stream CSV of latest search results |
| GET    | `/api/docs/`                | Swagger UI (interactive docs)       |
| GET    | `/api/redoc/`               | ReDoc documentation                 |
| GET    | `/api/schema/`              | Raw OpenAPI 3 schema (YAML)         |

### Example: `POST /api/search/`

```json
{
  "queries": ["Python Django tutorial", "REST API best practices"]
}
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/abdullafajal/valueserp_project.git
cd valueserp_project
```

### 2. Create a Virtual Environment & Install Dependencies

**Using uv (recommended — fast):**

```bash
uv sync
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\activate     # Windows
```

**Using pip (standard):**

```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

### 3. Configure API Key

Sign up at [ValueSERP](https://app.valueserp.com/playground) for a free API key, then:

```bash
export VALUESERP_API_KEY=your_api_key_here
```

### 4. Run Migrations

```bash
python manage.py migrate
```

### 5. Start the Development Server

```bash
python manage.py runserver
```

Visit:
- **Search UI** → http://127.0.0.1:8000/
- **Swagger Docs** → http://127.0.0.1:8000/api/docs/
- **ReDoc** → http://127.0.0.1:8000/api/redoc/

---

## Usage

1. **Enter Queries** — Type 1–5 search queries in the form fields
2. **Search** — Click "Search All Queries" — the frontend calls the DRF API via `fetch()`
3. **Filter Results** — Use the header filter inputs in each table column to hot-search/filter
4. **Sort** — Click column headers to sort ascending/descending
5. **Download CSV** — Click "Download CSV" to stream all results as a CSV file

---

## Project Structure

```
valueserp_project/
├── config/                 # Django project settings
│   ├── settings.py         # DRF + drf-spectacular config
│   ├── urls.py             # API docs routes (Swagger, ReDoc)
│   └── wsgi.py
├── search/                 # Search application
│   ├── serializers.py      # DRF serializers (input/output)
│   ├── services.py         # ValueSERP API service layer
│   ├── urls.py             # API + frontend URL routing
│   └── views.py            # DRF APIViews + TemplateView
├── templates/
│   ├── base.html           # Tabler + Tabulator layout
│   └── search/
│       └── home.html       # Search page (JS-driven, Tabulator tables)
├── manage.py
├── pyproject.toml          # Project metadata & dependencies (uv / PEP 621)
├── uv.lock                 # uv lockfile for reproducible installs
├── .python-version         # Python version pin for uv
├── requirements.txt        # Pip-compatible dependency list
├── .env.example
├── .gitignore
└── README.md
```

---

## Error Handling

| Scenario              | Behavior                                    |
|-----------------------|---------------------------------------------|
| Empty inputs          | Client-side + DRF serializer validation     |
| Missing API key       | 503 response with clear error message       |
| Invalid API key       | 401 caught and returned per-query           |
| Rate limit exceeded   | 429 caught with retry message               |
| No results found      | Informative message per query               |
| API timeout           | Timeout error with friendly message         |
| Network issues        | Connection error handling                   |

---

## Requirements

- **Python**: 3.10+
- **Django**: 5.2+
- **Django REST Framework**: 3.15+
- **drf-spectacular**: 0.28+
- **requests**: 2.31+
- **ValueSERP API Key**: [Get one free](https://app.valueserp.com/playground/)

---

## License

This project is for demonstration and coding assessment purposes.
