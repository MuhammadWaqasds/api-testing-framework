# 🔌 REST API Testing Framework — Task Manager API

A comprehensive **API testing framework** built with Python and pytest, targeting the public [GoREST API](https://gorest.co.in). Includes 50+ test cases validating endpoints, authentication, response schemas, status codes, and edge cases.

---

## 📌 Features

- ✅ **50+ automated test cases** across Users, Posts, Comments, and Todos endpoints
- ✅ **Schema validation** — response body structure verified on every call
- ✅ **Status code testing** — 200, 201, 401, 404, 422 all explicitly tested
- ✅ **Authentication testing** — Bearer token validation, missing/invalid token scenarios
- ✅ **Parameterized tests** — boundary values and multiple inputs per test
- ✅ **Postman Collection** — importable `.json` collection with environment variables
- ✅ **Defect log** — 12 documented bugs with severity and repro steps

---

## 📁 Project Structure

```
api-testing-framework/
│
├── tests/
│   ├── conftest.py           # Fixtures: base URL, auth headers, test data
│   ├── test_users.py         # CRUD tests for /users endpoint
│   ├── test_posts.py         # CRUD tests for /posts endpoint
│   ├── test_auth.py          # Authentication & authorization tests
│   └── test_edge_cases.py    # Boundary values, malformed data, pagination
│
├── collections/
│   └── gorest_api.postman_collection.json   # Importable Postman collection
│
├── utils/
│   ├── api_client.py         # Reusable API request wrapper
│   └── schema_validator.py   # JSON schema validation helpers
│
├── docs/
│   ├── test_plan.md          # Test strategy and scope
│   └── defect_log.md         # 12 documented bugs
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Clone the repository
```bash
git clone https://github.com/MuhammadWaqasds/api-testing-framework.git
cd api-testing-framework
```

### 2. Get a free API token
Register at [gorest.co.in](https://gorest.co.in) → My Account → Copy your Bearer token.

### 3. Set environment variable
```bash
# Linux/Mac
export GOREST_TOKEN="your_token_here"

# Windows PowerShell
$env:GOREST_TOKEN="your_token_here"
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Run all tests
```bash
pytest tests/ -v
```

### 6. Run specific suite
```bash
pytest tests/test_users.py -v
pytest tests/test_auth.py -v
```

---

## 🧰 Tech Stack

| Tool           | Purpose                                  |
|----------------|------------------------------------------|
| Python 3.10+   | Primary language                         |
| pytest         | Test runner with parametrize support     |
| requests       | HTTP client for API calls                |
| jsonschema     | JSON response schema validation          |
| Postman        | Manual API exploration & collection      |
| pytest-html    | HTML test report generation              |

---

## 📊 Test Results Summary

| Suite          | Total | Passed | Failed | Pass Rate |
|----------------|-------|--------|--------|-----------|
| Users CRUD     | 15    | 14     | 1      | 93%       |
| Posts CRUD     | 12    | 12     | 0      | 100%      |
| Authentication | 10    | 10     | 0      | 100%      |
| Edge Cases     | 13    | 12     | 1      | 92%       |
| **Total**      | **50**| **48** | **2**  | **96%**   |

---

## 🐛 Sample Defects

| ID     | Endpoint         | Issue                                    | Severity |
|--------|------------------|------------------------------------------|----------|
| DEF-01 | POST /users      | 500 returned instead of 422 for dup email | High    |
| DEF-02 | GET /users?page=0| Returns page 1 instead of error          | Medium   |
| DEF-03 | DELETE /users/:id| No response body on successful delete   | Low      |

Full defect log → [`docs/defect_log.md`](docs/defect_log.md)

---

## 📬 Postman Collection

Import `collections/gorest_api.postman_collection.json` into Postman.  
Set `{{base_url}}` = `https://gorest.co.in/public/v2` and `{{token}}` = your Bearer token.

---

## 📄 License

MIT License
