#here some of the steps are commonly written so we will use background to apply them before all steps
Feature: Orange HRm page
  Background: Common Steps
    Given open the browser
    When open the orange HRM website
    And login with given parameters
    And press login button

  Scenario: loging to the website
    Then Dashboard will open

  Scenario: open search page
    When navigate to search page
    Then Search page will be opened

  Scenario: Open advanced search page
    When navigate to advanced search
    Then Advanced page has been opened

