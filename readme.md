# Payment Transfers API – BDD Automation Framework

## 📌 Project Overview

This project is a BDD-based API automation framework designed to test a **Payment Transfers API**.

The API supports:

- Internal transfers
- Scheduled transfers
- Recurring transfers
- Currency conversion
- Spending limit validation

The framework is built using:

- Python
- Behave (BDD framework)
- Requests (HTTP client)
- JSON validation


## 🧠 Behavior Driven Development (BDD)

**BDD (Behavior Driven Development)** is a testing approach focused on describing system behavior in plain English **before writing automation code**.

It improves collaboration between:

- Developers
- QA engineers
- Product owners
- Business stakeholders

BDD scenarios are written using **Gherkin syntax**, which is human-readable.

**Example:**

```gherkin
Feature: Recurring Transfers

  Scenario: Weekly recurring transfer
    Given a valid recurring weekly transfer payload
    When I send a POST request to create a transfer
    Then the response status should be 201
    And the transfer status should be "pending"
```

## 🥒 Cucumber / Behave

### Cucumber
Cucumber is the original BDD tool that:

- Uses Gherkin syntax
- Connects plain English steps to automation code
- Supports multiple languages (Java, JS, Ruby, etc.)

### Behave
Behave is the Python implementation of Cucumber. It:

- Uses the same Gherkin syntax
- Maps steps to Python functions
- Executes scenarios as automated tests

> This project uses **Behave** because it integrates naturally with Python and API testing.

---

## 🌐 Requests Library

The **requests** library is used to send HTTP calls to the API.  
It allows:

- Sending GET / POST / PUT / DELETE requests
- Handling headers and authentication
- Parsing JSON responses
- Validating status codes

**Example:**
```python
response = requests.post(url, json=payload, headers=headers)
```
## 🏗 Project Structure

```arduino
Project/
├── feature/
│ ├── steps/
│ │ ├── recurring_steps.py
│ │ ├── transfer_steps.py
│ │ └── validation_steps.py
│ ├── recurring.feature
│ ├── transfers.feature
│ └── validation.feature
├── utils/
│ ├── api_client.py
│ └── config.py
├── readme.md
└── requirements.txt
```


## 📁 Components

### 1️⃣ Feature Files
- **Location:** `/features`
- **Written in:** Gherkin
- **Purpose:**
  - Describe system behavior
  - Contain business-readable scenarios

---

### 2️⃣ Step Definitions
- **Location:** `/features/steps`
- **Purpose:**
  - Python functions mapped to Gherkin steps
  - Contain automation logic
**Example:**
```python
@then("the response status should be 201")
def step_validate_status(context):
    assert context.response.status_code == 201
```

---

### 3️⃣ API Client Layer
- **Location:** `/utils/api_client.py`
- **Purpose:**
  - Centralize API calls
  - Avoid code duplication
  - Apply authentication headers
  - Handle base URL configuration


