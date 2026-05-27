import requests

BASE_URL = "https://reqres.in/api"
HEADERS = {"x-api-key": "reqres_6a64aa2ebb6d4f97ae806fdf0bee93b1"}

def test_login_success():
    payload = {
        "email": "eve.holt@reqres.in",
        "password": "cityslicka"
    }
    response = requests.post(f"{BASE_URL}/login", json=payload, headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert "token" in data

def test_login_missing_password():
    payload = {
        "email": "eve.holt@reqres.in"
    }
    response = requests.post(f"{BASE_URL}/login", json=payload, headers=HEADERS)
    assert response.status_code == 400
    data = response.json()
    assert data["error"] == "Missing password"

def test_register_success():
    payload = {
        "email": "eve.holt@reqres.in",
        "password": "pistol"
    }
    response = requests.post(f"{BASE_URL}/register", json=payload, headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert "id" in data

def test_register_missing_password():
    payload = {
        "email": "sydney@fife.com"
    }
    response = requests.post(f"{BASE_URL}/register", json=payload, headers=HEADERS)
    assert response.status_code == 400
    data = response.json()
    assert data["error"] == "Missing password"

def test_delayed_response():
    response = requests.get(f"{BASE_URL}/users?delay=2", headers=HEADERS)
    assert response.status_code == 200
    data = response.json()
    assert len(data["data"]) > 0