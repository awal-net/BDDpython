Feature: API Testing
  As a tester
  I want to test API endpoints
  So that I can ensure the API works correctly

  Scenario: Get users from API
    Given I am using the API for the current environment
    When I send a GET request to "/users"
    Then the response status should be 200
    And the response should contain a list of users

  Scenario: Create a new user
    Given I am using the API for the current environment
    When I send a POST request to "/users" with body:
      | key      | value             |
      | name     | John Doe          |
      | username | johndoe           |
      | email    | john@example.com  |
    Then the response status should be 201
    And the response should contain the created user