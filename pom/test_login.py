from selenium import webdriver
from loginpage import LoginPage
import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

#create page object
login_page = LoginPage(driver)

#use page methods instead of writing locators again
login_page.enter_username("standard_user")
login_page.enter_password("secret_sauce")
login_page.enter_login()

time.sleep(5)

#validate login by checking URL
assert "inventory" in driver.current_url
print("Login test passed!")

driver.quit()
