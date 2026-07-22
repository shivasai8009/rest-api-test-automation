"""
REST API Test Automation Script
--------------------------------
Target API : https://jsonplaceholder.typicode.com (free fake REST API, safe to hit)
Tech       : Python + Requests (HTTP calls) + PyTest (test runner/assertions) + JSON (test data)

What this proves for an interview:
- Understands HTTP methods (GET/POST/PUT/DELETE) and status codes (200/201/404)
- Can validate a JSON response body, not just the status code
- Knows how to parametrize tests instead of copy-pasting the same test
- Structures a project so data, client logic, and test logic are separated
"""

import json
import os

import pytest

DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "test_data.json")
with open(DATA_FILE) as f:
    DATA = json.load(f)


# ---------- GET: fetch a single post ----------

@pytest.mark.parametrize("post_id", DATA["valid_post_ids"])
def test_get_post_by_valid_id_returns_200(client, post_id):
    response = client.get(f"/posts/{post_id}")
    assert response.status_code == 200

    body = response.json()
    assert body["id"] == post_id
    assert "title" in body
    assert "body" in body
    assert "userId" in body


@pytest.mark.parametrize("post_id", DATA["invalid_post_ids"])
def test_get_post_by_invalid_id_returns_404(client, post_id):
    response = client.get(f"/posts/{post_id}")
    assert response.status_code == 404


# ---------- GET: list all posts ----------

def test_get_all_posts_returns_list(client):
    response = client.get("/posts")
    assert response.status_code == 200

    body = response.json()
    assert isinstance(body, list)
    assert len(body) == 100  # JSONPlaceholder always returns 100 seed posts


# ---------- POST: create a new post ----------

def test_create_post_returns_201(client):
    payload = DATA["new_post_payload"]
    response = client.post("/posts", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["userId"] == payload["userId"]
    assert "id" in body  # server should assign a new id


# ---------- PUT: update an existing post ----------

def test_update_post_returns_200(client):
    payload = DATA["update_post_payload"]
    post_id = payload["id"]
    response = client.put(f"/posts/{post_id}", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["title"] == payload["title"]


# ---------- DELETE: remove a post ----------

def test_delete_post_returns_200(client):
    response = client.delete("/posts/1")
    assert response.status_code == 200
