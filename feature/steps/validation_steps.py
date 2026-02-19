from behave import given, when, then
from utils.api_client import post_transfer
import json

@given("a transfer payload with negative amount")
def step_negative_amount(context):
    context.payload = {
        "from_account": "ACC100",
        "to_account": "ACC200",
        "amount": -50,
        "currency": "USD",
        "description": "Invalid",
        "scheduled_date": None,
        "recurring": {"enabled": False}
    }

@given("a transfer payload missing from_account")
def step_missing_field(context):
    context.payload = {
        "to_account": "ACC200",
        "amount": 50,
        "currency": "USD",
        "description": "Missing field",
        "scheduled_date": None,
        "recurring": {"enabled": False}
    }

@then("the response status should be 400")
def step_validate_400(context):
    assert context.response.status_code == 400