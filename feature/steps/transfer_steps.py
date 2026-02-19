from behave import given, when, then
from utils.api_client import post_transfer
import json

@given("a valid transfer payload")
def step_valid_transfer(context):
    context.payload = {
        "from_account": "ACC100",
        "to_account": "ACC200",
        "amount": 100,
        "currency": "USD",
        "description": "BDD test",
        "scheduled_date": None,
        "recurring": {"enabled": False}
    }

@given("a valid cross currency transfer payload")
def step_cross_currency(context):
    context.payload = {
        "from_account": "ACC100",
        "to_account": "ACC200",
        "amount": 100,
        "currency": "EUR",
        "description": "FX test",
        "scheduled_date": None,
        "recurring": {"enabled": False}
    }

@when("I send a POST request to create a transfer")
def step_send_request(context):
    context.response = post_transfer(context.payload)

@then("the response status should be 201")
def step_validate_status(context):
    assert context.response.status_code == 201

@then('the transfer status should be "{expected_status}"')
def step_validate_transfer_status(context, expected_status):
    json_data = context.response.json()
    assert json_data["status"] == expected_status

@then("exchange rate should be returned")
def step_validate_fx(context):
    json_data = context.response.json()
    assert "exchange_rate" in json_data
