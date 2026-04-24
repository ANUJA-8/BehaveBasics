Feature: OrangeHRM logo
  Scenario:logo presence on Orange HRM homepage
    Given launch chrome browser
    When open orange hrm homepage
    Then verify that the logo present on page
    And close browser 
