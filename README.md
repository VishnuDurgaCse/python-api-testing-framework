<h1 align="center">🔌 Python API Testing Framework</h1>
<p align="center">
  REST API test automation framework built with Python, requests library, and pytest
  covering CRUD operations, authentication, and schema validation on reqres.in
</p>

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![REST API](https://img.shields.io/badge/REST%20API-FF6C37?style=for-the-badge&logo=postman&logoColor=white)

---

## 📌 What This Project Covers

- ✅ REST API testing with Python requests library
- ✅ CRUD operations — GET, POST, PUT, DELETE
- ✅ JSON schema validation
- ✅ Authentication flow testing
- ✅ Positive and negative test scenarios
- ✅ HTML test reports with pytest-html

---

## 📁 Project Structure

python-api-testing-framework/
├── test_users.py
├── test_auth.py
├── conftest.py
├── pytest.ini
└── reports/

---

## 🧪 Test Coverage

### Module 1 — User API Tests
| Test | Method | Scenario | Result |
|---|---|---|---|
| test_get_all_users | GET | Fetch all users page 1 | ✅ Pass |
| test_get_single_user | GET | Fetch user by ID with schema validation | ✅ Pass |
| test_get_user_not_found | GET | Fetch non-existent user | ✅ Pass |
| test_create_user | POST | Create new user | ✅ Pass |
| test_update_user | PUT | Update existing user | ✅ Pass |
| test_delete_user | DELETE | Delete user by ID | ✅ Pass |
| test_get_users_page_2 | GET | Pagination validation | ✅ Pass |

### Module 2 — Auth API Tests
| Test | Method | Scenario | Result |
|---|---|---|---|
| test_login_success | POST | Login with valid credentials | ✅ Pass |
| test_login_missing_password | POST | Login without password | ✅ Pass |
| test_register_success | POST | Register with valid data | ✅ Pass |
| test_register_missing_password | POST | Register without password | ✅ Pass |
| test_delayed_response | GET | API response delay handling | ✅ Pass |

---

## ▶️ How to Run

Install dependencies
pip install requests pytest pytest-html jsonschema

Run all tests
pytest

View Report
Open reports/report.html in browser after running tests

---

## 📊 Test Results

12 tests passing across 2 modules

---

## 📸 Sample Report

![Test Report](test_report.png)

---

## 🔑 Key Concepts Used

- ✅ requests library — GET, POST, PUT, DELETE
- ✅ JSON schema validation with jsonschema
- ✅ pytest fixtures for base URL and headers
- ✅ Status code assertions
- ✅ Response body validation
- ✅ Negative and edge case testing

---

## 👩‍💻 Author

**Vishnu Durga S**
🔗 [GitHub](https://github.com/VishnuDurgaCse)
📧 vishnudurgacs@gmail.com
