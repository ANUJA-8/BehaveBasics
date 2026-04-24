Feature: Login on orange hrm page
  Scenario: Loging with orange HRM with valid parameters
    Given Open chrome browser
    When Orange HRM link is open
    And add username "admin" & password "admin123" to login
    And click on login button
    Then User should successfully login with dashboard page

  Scenario Outline: Login with orange hrm with multiple parameters
    Given Open chrome browser
    When Orange HRM link is open
    And add username "<username>" & password "<password>" to login
    And click on login button
    Then User should successfully login with dashboard page
    Examples:
    |username|password|
    |admin   |admin123|
    |admin123|admin   |
    |adminxyz|admin123|
    |admin   |adminxyz|
