Feature: Recurring Transfers

  Scenario: Weekly recurring transfer
    Given a valid recurring weekly transfer payload
    When I send a POST request to create a transfer
    Then the response status should be 201
    And the transfer status should be "pending"