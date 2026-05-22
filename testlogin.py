# Gherkin Syntax (inline)
# Feature: Login Functionality Test
#   Scenario: Successful login with valid credentials
#     Given user is on login page
#     When user enters correct username and password
#     And clicks login button
#     Then user should see success message
#
#   Scenario: Failed login with wrong password
#     Given user is on login page
#     When user enters correct username but wrong password
#     And clicks login button
#     Then user should see error message

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Setup driver (pastikan chromedriver sudah ada)
driver = webdriver.Chrome()

# URL
url = "https://the-internet.herokuapp.com/login"

def test_login_success():
    driver.get(url)
    time.sleep(2)

    # input username & password benar
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    time.sleep(2)

    message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "flash"))
    ).text
    assert "You logged into a secure area!" in message
    print("Test 1 Passed: Login sukses")

def test_login_failed():
    driver.get(url)
    time.sleep(2)

    # username benar, password salah
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("wrongpassword")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    time.sleep(2)

    message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "flash"))
    ).text
    assert "Your password is invalid!" in message
    print("Test 2 Passed: Login gagal")

    time.sleep(2)

# Run tests
test_login_success()
test_login_failed()

# close browser
driver.quit()
