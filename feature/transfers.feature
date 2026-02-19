Feature: Transfers API

  Scenario: Successful immediate transfer
    Given a valid transfer payload
    When I send a POST request to create a transfer
    Then the response status should be 201
    And the transfer status should be "completed"

  Scenario: Cross currency transfer
    Given a valid cross currency transfer payload
    When I send a POST request to create a transfer
    Then the response status should be 201
    And exchange rate should be returned