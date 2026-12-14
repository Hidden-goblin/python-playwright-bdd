Feature: Access Sauce Demo

  As an End-User,
  I want to access the Sauce Demo website
  So that I could browse the fake shop

  Business rules:
    - Providing the correct URL is required. The given URL will depend on the environment. However 'sauce-demo' must be a part of the URL


  Scenario: Happy path
    When "the user" accesses "sauce-demo" website
    Then "the user" would see the "Log In" header action text
    And "the user" would see the "sauce labs" logo
