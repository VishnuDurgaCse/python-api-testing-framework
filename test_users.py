import requests
import jsonschema

BASE_URL = "https://reqres.in/api"
HEADERS = {"x-api-key": "reqres_6a64aa2ebb6d4f97ae806fdf0bee93b1"}

user_schema = {
    "type": "object",
    "properties": {
        "id": {"type": "number"},
        "email": {"type": "string"},
        "first_name": {"type": "string"},
        "last_name": {"type": "string"},
        "avatar": {"type": "string"}
    },
    "required": ["id", "email", "first_name", "last_name"]
}

def test_get_all_users():
    response = requests.get(f"{BASE_URL}/users?page=1", headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert data["page"] == 1
    assert len(data["data"]) > 0

def test_get_single_user():
    response = requests.get(f"{BASE_URL}/users/1", headers=HEADERS)
    assert response.status_code == 200
    data = response.json()["data"]
    jsonschema.validate(instance=data, schema=user_schema)
    assert data["id"] == 1

def test_get_user_not_found():
    response = requests.get(f"{BASE_URL}/users/999", headers=HEADERS)
    assert response.status_code == 404

def test_create_user():
    payload = {"name": "Vishnu", "job": "QA Engineer"}
    response = requests.post(f"{BASE_URL}/users", json=payload, headers=HEADERS)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Vishnu"
    assert data["job"] == "QA Engineer"
    assert "id" in data
    assert "createdAt" in data

def test_update_user():
    payload = {"name": "Vishnu Durga", "job": "Senior QA Engineer"}
    response = requests.put(f"{BASE_URL}/users/1", json=payload, headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Vishnu Durga"
    assert "updatedAt" in data

def test_delete_user():
    response = requests.delete(f"{BASE_URL}/users/1", headers=HEADERS)
    assert response.status_code == 204

def test_get_users_page_2():
    response = requests.get(f"{BASE_URL}/users?page=2", headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert data["page"] == 2
    assert len(data["data"]) > 0