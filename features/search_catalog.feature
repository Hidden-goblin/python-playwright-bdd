Feature: Search Catalog
  As an End-User,
  I want to be able to search the catalog
  So that I will find items quicker

  Business Rules:
    - The search functionality is available from the landing page
    - Where no item is found, the user is prompted with an explicit message


  Scenario: Search is available from the main page
    When "the user" accesses "sauce-demo" website
    Then "the user" will see the search functionality


  Scenario: Searching for an existing item
    Given "the user" is on the landing page
    When "the user" searches for "jackets"
    Then "the user" will get "2" results

  Scenario: Searching for an absent item
    Given "the user" is on the landing page
    When "the user" searches for "hard drive"
    Then "the user" will get "0" results
    And "the user" will see an explicit message "No results found for hard drive"