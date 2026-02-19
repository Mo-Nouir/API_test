Feature: Transfer Validation

  Scenario: Negative amount validation
    Given a transfer payload with negative amount
    When I send a POST request to create a transfer
    Then the response status should be 400

  Scenario: Missing required field
    Given a transfer payload missing from_account
    When I send a POST request to create a transfer
    Then the response status should be 400