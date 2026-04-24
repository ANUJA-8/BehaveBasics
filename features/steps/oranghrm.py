# #to run: behave features\orangehrm.feature
# from behave import *
# from selenium.webdriver.common.by import By
#
# from selenium import webdriver
# @given(u'launch chrome browser')
# def launchBrowser(context):
#     context.driver=webdriver.Chrome()
#
# @when(u'open orange hrm homepage')
# def openHomepage(context):
#     context.driver.get("https://orangehrm.com/")
#
# @then(u'verify that the logo present on page')
# def verify_logo(context):
#     status = context.driver.find_element(By.XPATH,"//img[@alt='OrangeHRM Logo']").is_displayed()
#     print(status)
#     # assert status is True
# @then(u'close browser')
# def closeBr(context):
#     context.driver.close()
