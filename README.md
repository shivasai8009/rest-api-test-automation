# REST API Test Automation Script

A small Python test automation project that validates a public REST API using
**Requests** (to make HTTP calls), **PyTest** (to run tests and assert results),
and a **JSON** file (to drive test data).

Target API: [https://jsonplaceholder.typicode.com](https://jsonplaceholder.typicode.com)
— a free, public fake REST API made for exactly this kind of testing/demo work.
No login or API key needed.

---

## Why this project exists

This is a portfolio project built to demonstrate practical test automation skills:
reading HTTP status codes, validating JSON response bodies, and structuring an
automated test suite the way a QE/Automation Engineer would — not just calling
an API manually.

---

## Project Structure

```
rest-api-test-automation/
├── README.md
├── requirements.txt
├── pytest.ini
├── data/
│   └── test_data.json        # test inputs (ids, payloads) — kept separate from test logic
├── utils/
│   └── api_client.py         # thin wrapper around requests (base URL, GET/POST/PUT/DELETE)
└── tests/
    ├── conftest.py           # shared pytest fixtures (client, test_data)
    └── test_api.py           # the actual test cases
```

**Why split it this way?**
- `utils/api_client.py` — all HTTP logic lives in one place. If the base URL or
  headers change, you edit one file, not ten tests.
- `data/test_data.json` — test inputs are separate from test code, so you can
  add new IDs or payloads without touching Python.
- `tests/` — the actual assertions: what status code and what fields we expect.

---

## What it tests

| Test | Method | What it checks |
|---|---|---|
| `test_get_post_by_valid_id_returns_200` | GET | Valid post IDs return `200` and the right fields (parametrized over 5 IDs from JSON) |
| `test_get_post_by_invalid_id_returns_404` | GET | Invalid/negative IDs return `404` (parametrized) |
| `test_get_all_posts_returns_list` | GET | `/posts` returns a JSON list of 100 items |
| `test_create_post_returns_201` | POST | Creating a post returns `201` and echoes the payload |
| `test_update_post_returns_200` | PUT | Updating a post returns `200` with updated fields |
| `test_delete_post_returns_200` | DELETE | Deleting a post returns `200` |

---

## How to run it

**1. Clone / open the folder, then create a virtual environment (recommended):**
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

**2. Install dependencies:**
```bash
pip install -r requirements.txt
```

**3. Run the tests:**
```bash
pytest
```

**4. (Optional) Generate an HTML test report:**
```bash
pytest --html=reports/report.html --self-contained-html
```
Open `reports/report.html` in a browser to see a formatted pass/fail report.

**Note:** this needs normal internet access, since it calls a real public API.
It will not run inside network-locked sandboxes (like this chat's code sandbox,
which only allows a short list of package-registry domains) — run it on your own
laptop and it will work.

---

## Sample output (what to expect)

```
tests/test_api.py::test_get_post_by_valid_id_returns_200[1] PASSED
tests/test_api.py::test_get_post_by_valid_id_returns_200[5] PASSED
tests/test_api.py::test_get_post_by_valid_id_returns_200[10] PASSED
tests/test_api.py::test_get_post_by_valid_id_returns_200[50] PASSED
tests/test_api.py::test_get_post_by_valid_id_returns_200[100] PASSED
tests/test_api.py::test_get_post_by_invalid_id_returns_404[0] PASSED
tests/test_api.py::test_get_post_by_invalid_id_returns_404[-1] PASSED
tests/test_api.py::test_get_post_by_invalid_id_returns_404[9999] PASSED
tests/test_api.py::test_get_all_posts_returns_list PASSED
tests/test_api.py::test_create_post_returns_201 PASSED
tests/test_api.py::test_update_post_returns_200 PASSED
tests/test_api.py::test_delete_post_returns_200 PASSED

============================== 12 passed in 2.1s ==============================
```

---

## How to explain this in an interview

Keep it short and structured — walk through it like a story, not a code dump.

**1. What it is (10 seconds):**
> "I built a small Python script that automatically tests a REST API — it
> checks status codes and response data for GET, POST, PUT, and DELETE
> requests, instead of me checking each endpoint manually in Postman."

**2. Why you built it this way (structure):**
> "I split it into three parts: an API client that wraps `requests`, a JSON
> file that holds my test data, and the test file itself. That way if the
> API changes, or I want to add a new test case, I'm not rewriting
> everything — I just update the relevant piece."

**3. What it proves you understand:**
- HTTP methods and status codes (`200` OK, `201` Created, `404` Not Found)
- Validating a JSON response body, not just the status code
- Parametrized testing — running the same test logic against multiple inputs
  (5 valid IDs, 3 invalid IDs) without copy-pasting
- Fixtures (`conftest.py`) — sharing setup code (like the API client) across
  many tests cleanly

**4. If they ask "what would you add next?" (good answer to have ready):**
- Negative/edge-case tests (empty payloads, wrong data types)
- Response time assertions (e.g., response should be under 500ms)
- CI integration — run this automatically on every GitHub push via GitHub Actions
- Logging failed requests to a file for easier debugging

**5. If they ask "why JSONPlaceholder and not a real product API?":**
> "It's a public API made specifically for testing and prototyping, so I could
> focus on the automation logic itself rather than needing test credentials
> or a backend of my own. The same client/test structure works against any
> REST API — I'd just change the base URL and payloads."

---

## Pushing this to GitHub

```bash
cd rest-api-test-automation
git init
git add .
git commit -m "Add REST API test automation script (Python, Requests, PyTest)"
git branch -M main
git remote add origin https://github.com/shivasai8009/rest-api-test-automation.git
git push -u origin main
```

(Create the empty repo on GitHub first — go to github.com → New Repository →
name it `rest-api-test-automation` → don't initialize with a README since you
already have one → then run the commands above.)
