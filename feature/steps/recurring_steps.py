from behave import given, when, then
from datetime import datetime, timedelta
from utils.api_client import post_transfer


@given("a valid recurring weekly transfer payload")
def step_valid_recurring_payload(context):
    future_date = (datetime.now() + timedelta(days=1)).isoformat()
    end_date = (datetime.now() + timedelta(days=30)).isoformat()

    context.payload = {
        "from_account": "ACC100",
        "to_account": "ACC200",
        "amount": 100.00,
        "currency": "USD",
        "description": "Weekly recurring test",
        "scheduled_date": future_date,
        "recurring": {
            "enabled": True,
            "frequency": "weekly",
            "end_date": end_date
        }
    }


@when("I send a POST request to create a transfer")
def step_send_post(context):
    context.response = post_transfer(context.payload)


@then("the response status should be 201")
def step_validate_status_code(context):
    assert context.response.status_code == 201, \
        f"Expected 201 but got {context.response.status_code}"


@then('the transfer status should be "{expected_status}"')
def step_validate_transfer_status(context, expected_status):
    response_json = context.response.json()
    assert response_json["status"] == expected_status, \
        f"Expected status {expected_status} but got {response_json['status']}"

