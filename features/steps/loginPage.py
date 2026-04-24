from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
@given(u'Open chrome browser')
def openBr(context):
    context.driver=webdriver.Chrome()
    context.wait=WebDriverWait(context.driver,10)

@when(u'Orange HRM link is open')
def openURL(context):
    context.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    context.wait.until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )
# @when(u'add username "admin" & password "admin123" to login')
@when(u'add username "{user}" & password "{pwd}" to login') #if we add username pass in curly braces it will be treat as parameters
def userPass(context,user,pwd):
    context.driver.find_element(By.NAME,"username").send_keys(user)
    context.driver.find_element(By.NAME,"password").send_keys(pwd)
    # print(use)
    # print(passw)


@when(u'click on login button')
def button(context):
    context.driver.find_element(By.XPATH,"//button[@type='submit']").click()

# @then(u'User should successfully login with dashboard page')
# def login(context):
#     context.wait.until(
#         EC.visibility_of_element_located((By.XPATH, "//h6[normalize-space()='Dashboard']"))
#     )
#     text=context.driver.find_element(By.XPATH,"//h6[normalize-space()='Dashboard']").text
#     # print(text)
#     assert text=="Dashboard"
#     context.driver.close()

####while running the code for multiple usernames and password in some case the wrong credencials pass the page to login page and not to the dashboard page so we have to modify the code slightly
@then(u'User should successfully login with dashboard page')
def login(context):
    try:
        element = context.wait.until(
            EC.visibility_of_element_located((By.XPATH, "//h6[normalize-space()='Dashboard']"))
        )
        text = element.text
        assert text == "Dashboard", "Dashboard text not matched"

    except Exception as e:
        context.driver.quit()
        assert False, f"Test failed: {str(e)}"

    context.driver.quit()
